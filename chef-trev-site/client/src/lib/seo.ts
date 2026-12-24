import { useEffect } from "react";

const SITE_URL = "https://cheftrevpresents.com";

export interface PageHead {
  title: string;
  description?: string;
  keywords?: string;
  /** Route path, used for the canonical and og:url. Leave out for pages that have no address of their own (404). */
  path?: string;
  image?: string;
  noindex?: boolean;
}

export interface CollectedHead {
  page: PageHead | null;
  jsonLd: { id: string; data: object }[];
}

/** Filled in while scripts/prerender.ts renders a page to HTML. Always null in the browser. */
let collecting: CollectedHead | null = null;

export function collectHead<T>(render: () => T): { result: T; head: CollectedHead } {
  const head: CollectedHead = { page: null, jsonLd: [] };
  collecting = head;
  try {
    return { result: render(), head };
  } finally {
    collecting = null;
  }
}

export function collectJsonLd(id: string, data: object) {
  collecting?.jsonLd.push({ id, data });
}

/** The head tags a page needs, as [selector attribute, key, value]. Undefined value = the tag should not be there. */
export function headTags(head: PageHead) {
  const url = head.path && `${SITE_URL}${head.path}`;
  const image = head.image && (head.image.startsWith("http") ? head.image : `${SITE_URL}${head.image}`);
  const meta: ["name" | "property", string, string | undefined][] = [
    ["name", "description", head.description],
    ["name", "keywords", head.keywords],
    ["name", "robots", head.noindex ? "noindex, follow" : undefined],
    ["property", "og:title", head.title],
    ["property", "og:description", head.description],
    ["property", "og:url", url],
    ["property", "og:type", "website"],
    ["property", "og:image", image],
    ["name", "twitter:title", head.title],
    ["name", "twitter:description", head.description],
    ["name", "twitter:image", image],
  ];
  return { meta, canonical: url };
}

function applyHead(head: PageHead) {
  document.title = head.title;
  const { meta, canonical } = headTags(head);
  for (const [attr, key, content] of meta) {
    let tag = document.querySelector(`meta[${attr}="${key}"]`);
    if (content === undefined) {
      tag?.remove();
      continue;
    }
    if (!tag) {
      tag = document.createElement("meta");
      tag.setAttribute(attr, key);
      document.head.appendChild(tag);
    }
    tag.setAttribute("content", content);
  }
  let link = document.querySelector('link[rel="canonical"]');
  if (!canonical) {
    link?.remove();
    return;
  }
  if (!link) {
    link = document.createElement("link");
    link.setAttribute("rel", "canonical");
    document.head.appendChild(link);
  }
  link.setAttribute("href", canonical);
}

/** Title, description, canonical and share tags for one page. Written into the HTML at build time, and kept right as visitors move between pages. */
export function usePageHead(head: PageHead) {
  if (collecting) collecting.page = head;
  useEffect(() => applyHead(head), [JSON.stringify(head)]);
}
