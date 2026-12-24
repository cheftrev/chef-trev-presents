// Opens every page of the built site at 390px (Design Manifesto §6) and flags what breaks there.
//
//   npx vite build && node scripts/phone-check.mjs              every page
//   npx vite build && node scripts/phone-check.mjs /menu /about just these
//   node scripts/phone-check.mjs --self-test                    proves the check still catches a bad layout
//
// Screenshots land in phone-check/. Exit 1 = problems found, 2 = no browser here.
// Uses a globally installed Playwright (Claude cloud sessions have it; CI installs it), so nothing
// is added to package.json or the lockfile. It never submits the inquiry form.
import { execSync } from "node:child_process";
import fs from "node:fs";
import http from "node:http";
import { createRequire } from "node:module";
import path from "node:path";

const SITE = path.resolve(import.meta.dirname, "..");
const DIST = path.join(SITE, "dist/public");
const SHOTS = path.join(SITE, "phone-check");
const FONT_HOSTS = ["fonts.googleapis.com", "fonts.gstatic.com"];

async function openBrowser() {
  const require = createRequire(import.meta.url);
  const root = execSync("npm root -g").toString().trim();
  const found = ["playwright", "playwright-core"].map((n) => path.join(root, n)).find((d) => fs.existsSync(d));
  if (found) {
    const { chromium } = require(found);
    const browser = (await chromium.launch({ channel: "chrome" }).catch(() => null)) ?? (await chromium.launch().catch(() => null));
    if (browser) return browser;
  }
  console.error("No browser available here, so nothing was checked. Push the branch and read the \"Phone check\" run on the pull request.");
  process.exit(2);
}

const newPhone = (browser) =>
  browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, reducedMotion: "reduce" });

/** Runs in the page. */
function measure() {
  const broken = [];
  const look = [];
  const shown = (el) => el.checkVisibility({ checkVisibilityCSS: true }) && el.getBoundingClientRect().width > 0;
  const name = (el) => `"${(el.innerText || el.getAttribute("aria-label") || "").trim().replace(/\s+/g, " ").slice(0, 50)}"`;
  const screen = document.documentElement.clientWidth;

  if (document.documentElement.scrollWidth > screen + 1) {
    const past = [...document.body.querySelectorAll("*")].filter((el) => shown(el) && el.getBoundingClientRect().right > screen + 1);
    const culprits = past.filter((el) => !past.includes(el.parentElement)).slice(0, 3).map((el) => `<${el.tagName.toLowerCase()}> ${name(el)}`);
    broken.push(`page slides sideways, ${document.documentElement.scrollWidth}px wide on a ${screen}px screen: ${culprits.join(", ")}`);
  }

  // The site has no shared button class, so a CTA is any link or button with side padding plus a border or fill.
  const isCta = (el) => {
    const s = getComputedStyle(el);
    const filled = s.backgroundColor !== "rgba(0, 0, 0, 0)" && s.backgroundColor !== "transparent";
    return parseFloat(s.paddingLeft) >= 16 && (filled || parseFloat(s.borderTopWidth) > 0);
  };
  for (const cta of [...document.querySelectorAll("a, button")].filter((el) => shown(el) && el.innerText?.trim() && isCta(el))) {
    const range = document.createRange();
    range.selectNodeContents(cta);
    const rows = [];
    for (const r of range.getClientRects()) if (r.width > 1 && !rows.some((t) => Math.abs(t - r.top) < r.height / 2)) rows.push(r.top);
    if (rows.length > 1) broken.push(`button text wraps to ${rows.length} lines: ${name(cta)}`);
    const h = Math.round(cta.getBoundingClientRect().height);
    if (h < 40) look.push(`button is only ${h}px tall, hard to tap: ${name(cta)}`);
  }

  for (const img of document.images) {
    if (shown(img) && img.complete && !img.naturalWidth) broken.push(`photo didn't load: ${img.getAttribute("src")}`);
  }
  return { broken, look };
}

async function selfTest(browser) {
  const page = await (await newPhone(browser)).newPage();
  const cta = (text) => `<a href="#" style="display:inline-block;padding:14px 32px;border:1px solid;font:12px sans-serif;letter-spacing:.2em">${text}</a>`;
  const html = (body) => `<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><body style="margin:20px">${body}`;
  await page.setContent(html(`${cta("REQUEST YOUR SEAT AT THE NEXT CHEF'S TABLE DINNER")}<div style="width:600px">too wide</div>`));
  const bad = await page.evaluate(measure);
  await page.setContent(html(cta("REQUEST YOUR SEAT")));
  const good = await page.evaluate(measure);
  const ok = bad.broken.some((b) => b.includes("sideways")) && bad.broken.some((b) => b.includes("wraps")) && good.broken.length === 0;
  console.log(ok ? "Self-test passed: caught the bad layout, left the good one alone." : `Self-test FAILED: ${JSON.stringify({ bad, good })}`);
  return ok;
}

/** Serves dist/public the way Netlify does: real files first, then index.html. */
function serve() {
  const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp", ".woff2": "font/woff2" };
  const server = http.createServer((req, res) => {
    const wanted = path.join(DIST, path.normalize(decodeURIComponent(new URL(req.url, "http://x").pathname)));
    const isFile = wanted.startsWith(DIST) && fs.existsSync(wanted) && fs.statSync(wanted).isFile();
    if (!isFile && path.extname(wanted)) return res.writeHead(404).end();
    const file = isFile ? wanted : path.join(DIST, "index.html");
    res.writeHead(200, { "Content-Type": types[path.extname(file)] ?? "application/octet-stream" });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((done) => server.listen(0, "127.0.0.1", () => done(`http://127.0.0.1:${server.address().port}`)));
}

/** Every fixed route in App.tsx, so new pages are picked up on their own. */
function routes() {
  const app = fs.readFileSync(path.join(SITE, "client/src/App.tsx"), "utf8");
  return [...app.matchAll(/<Route path=\{?"(\/[^":]*)"/g)].map((m) => m[1]);
}

const args = process.argv.slice(2);
const browser = await openBrowser();
if (args[0] === "--self-test") {
  const ok = await selfTest(browser);
  await browser.close();
  process.exit(ok ? 0 : 1);
}

const origin = await serve();
const phone = await newPhone(browser);
// Fonts are allowed because they change the layout. Everything else off-site is blocked, analytics included.
await phone.route(
  (url) => url.origin !== origin && !FONT_HOSTS.includes(url.hostname),
  (route) => route.abort(),
);
fs.mkdirSync(SHOTS, { recursive: true });

const pages = args.length ? args : routes();
const lines = [];
let bad = 0;
for (const route of pages) {
  const page = await phone.newPage();
  const crashes = [];
  page.on("pageerror", (e) => crashes.push(`page error: ${e.message.split("\n")[0]}`));
  await page.goto(origin + route, { waitUntil: "load" });
  await page.waitForSelector("h1", { timeout: 10_000 }).catch(() => crashes.push("no headline appeared, the page may be blank"));
  await page.evaluate(async () => {
    await document.fonts.ready;
    const pause = (ms) => new Promise((r) => setTimeout(r, ms));
    for (let y = 0; y < document.body.scrollHeight; y += 500) {
      window.scrollTo({ top: y, behavior: "instant" });
      await pause(80);
    }
    window.scrollTo({ top: 0, behavior: "instant" });
    await pause(300);
  });
  const { broken, look } = await page.evaluate(measure);
  broken.unshift(...crashes);
  await page.screenshot({ path: path.join(SHOTS, `${route === "/" ? "home" : route.slice(1).replaceAll("/", "_")}.jpg`), type: "jpeg", quality: 70, fullPage: true });
  await page.close();
  if (broken.length) bad++;
  if (broken.length || look.length) lines.push(route, ...broken.map((b) => `  - PROBLEM: ${b}`), ...look.map((l) => `  - Look at: ${l}`));
}
await browser.close();

const summary = [bad ? `${bad} of ${pages.length} pages have problems on a phone.` : `All ${pages.length} pages pass on a phone.`, "", ...lines].join("\n");
console.log(summary);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `## Phone check\n\n${summary}\n`);
process.exit(bad ? 1 : 0);
