import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { build, type Plugin, type ResolvedConfig } from "vite";

type Entry = typeof import("./client/src/entry-prerender");

const escapeHtml = (s: string) =>
  s.replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

/** Every fixed route in App.tsx, so a new page is picked up on its own. */
function routes(root: string) {
  const app = fs.readFileSync(path.join(root, "src/App.tsx"), "utf8");
  return [...app.matchAll(/<Route path=\{?"(\/[^":]*)"/g)].map((m) => m[1]).filter((r) => r !== "/404");
}

function page(shell: string, route: string, entry: Entry) {
  const { html, head } = entry.render(route);
  if (!head.page) throw new Error(`${route} never called usePageHead, so it has no title or description`);

  // React puts image preloads ahead of the markup. Keep the first (the hero) and move it to the head.
  const preloads = html.match(/^(?:<link rel="preload"[^>]*>)+/)?.[0] ?? "";
  // Netlify rewrites any form marked data-netlify, which would no longer match what React expects to take over.
  // It already finds the form through the hidden copy in index.html, so leave the mark off the visible one.
  const body = html.slice(preloads.length).replace(' data-netlify="true" netlify-honeypot="bot-field"', "");
  const hero = preloads.match(/^<link[^>]*>/)?.[0];

  let out = shell;
  const swap = (find: RegExp, to: string) => {
    if (!find.test(out)) throw new Error(`${route}: nothing in index.html matches ${find}`);
    out = out.replace(find, () => to);
  };

  const { meta, canonical } = entry.headTags(head.page);
  const extra: string[] = [];
  swap(/<title>.*?<\/title>/, `<title>${escapeHtml(head.page.title)}</title>`);
  for (const [attr, key, content] of meta) {
    const tag = content === undefined ? "" : `<meta ${attr}="${key}" content="${escapeHtml(content)}" />`;
    const existing = new RegExp(`<meta ${attr}="${key}"[^>]*>`);
    if (existing.test(out)) swap(existing, tag);
    else if (tag) extra.push(tag);
  }
  swap(/<link rel="canonical"[^>]*>/, canonical ? `<link rel="canonical" href="${escapeHtml(canonical)}" />` : "");
  if (hero) extra.push(hero);
  for (const { id, data } of head.jsonLd) {
    extra.push(`<script type="application/ld+json" id="${id}">${JSON.stringify(data).replace(/</g, "\\u003c")}</script>`);
  }
  swap(/<\/head>/, `  ${extra.join("\n    ")}\n  </head>`);
  swap(/<div id="root"><\/div>/, `<div id="root" data-page="${route}">${body}</div>`);
  return out;
}

/**
 * After the normal build, writes each route as its own HTML file with its real text, title, description and
 * canonical, so search engines and AI tools can read the site without running scripts.
 *   /about -> about.html (Netlify serves it at /about)    anything unknown -> 404.html
 */
export function prerender(): Plugin {
  let config: ResolvedConfig;
  return {
    name: "prerender",
    apply: "build",
    configResolved(resolved) {
      config = resolved;
    },
    async closeBundle() {
      const outDir = config.build.outDir;
      const serverDir = path.resolve(outDir, "../prerender");
      await build({
        configFile: false,
        root: config.root,
        envDir: config.envDir,
        resolve: { alias: config.resolve.alias },
        define: config.define,
        esbuild: { jsx: "automatic" },
        logLevel: "warn",
        publicDir: false,
        build: {
          ssr: path.join(config.root, "src/entry-prerender.tsx"),
          outDir: serverDir,
          emptyOutDir: true,
          rollupOptions: { output: { entryFileNames: "entry.mjs" } },
        },
      });
      const entry: Entry = await import(pathToFileURL(path.join(serverDir, "entry.mjs")).href);
      const shell = fs.readFileSync(path.join(outDir, "index.html"), "utf8");

      const list = routes(config.root);
      for (const route of list) {
        const file = path.join(outDir, route === "/" ? "index.html" : `${route.slice(1)}.html`);
        fs.mkdirSync(path.dirname(file), { recursive: true });
        fs.writeFileSync(file, page(shell, route, entry));
      }
      fs.writeFileSync(path.join(outDir, "404.html"), page(shell, "/404", entry));
      config.logger.info(`prerendered ${list.length} pages and 404.html`);
    },
  };
}
