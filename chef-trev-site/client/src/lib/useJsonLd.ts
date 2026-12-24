import { useEffect } from "react";
import { collectJsonLd } from "@/lib/seo";

const SITE_URL = "https://cheftrevpresents.com";

export function breadcrumb(pageName: string, path: string) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
      { "@type": "ListItem", position: 2, name: pageName, item: `${SITE_URL}${path}` },
    ],
  };
}

export function breadcrumb3(
  parentName: string,
  parentPath: string,
  pageName: string,
  path: string
) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: `${SITE_URL}/` },
      { "@type": "ListItem", position: 2, name: parentName, item: `${SITE_URL}${parentPath}` },
      { "@type": "ListItem", position: 3, name: pageName, item: `${SITE_URL}${path}` },
    ],
  };
}

export function useJsonLd(id: string, data: object) {
  collectJsonLd(id, data);
  useEffect(() => {
    let script = document.getElementById(id) as HTMLScriptElement | null;
    if (!script) {
      script = document.createElement("script");
      script.type = "application/ld+json";
      script.id = id;
      document.head.appendChild(script);
    }
    script.textContent = JSON.stringify(data);
    return () => {
      script?.remove();
    };
  }, [id, JSON.stringify(data)]);
}
