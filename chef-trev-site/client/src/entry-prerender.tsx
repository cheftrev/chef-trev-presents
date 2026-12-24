import { renderToString } from "react-dom/server";
import { Router } from "wouter";
import App from "./App";
import { collectHead, headTags } from "./lib/seo";

export { headTags };

/** One page as HTML, with the title, description and structured data it asked for. Used only at build time. */
export function render(path: string) {
  const { result, head } = collectHead(() =>
    renderToString(
      <Router ssrPath={path}>
        <App />
      </Router>
    )
  );
  return { html: result, head };
}
