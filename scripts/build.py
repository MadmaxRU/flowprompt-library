from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "prompts.json"
BASE_URL = "https://madmaxru.github.io/flowprompt-library"
TELEGRAM_URL = "https://t.me/+fw2FOcllrAwyOThi"


def prompt_page(item: dict[str, object]) -> str:
    title = html.escape(str(item["title"]))
    summary = html.escape(str(item["summary"]))
    logic = html.escape(str(item["logic"]))
    example = html.escape(str(item["example"]))
    prompt = html.escape(str(item["prompt"]))
    category = html.escape(str(item["category"]))
    slug = str(item["slug"])
    tools = "".join(f"<span>{html.escape(str(tool))}</span>" for tool in item["tools"])
    tags = ", ".join(str(tag) for tag in item["tags"])

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — FlowPrompt</title>
  <meta name="description" content="{summary}">
  <meta name="keywords" content="prompt engineering, {html.escape(tags)}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{BASE_URL}/prompts/{slug}/">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{summary}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{BASE_URL}/prompts/{slug}/">
  <meta property="og:image" content="{BASE_URL}/assets/robot-business.webp">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{summary}">
  <meta name="twitter:image" content="{BASE_URL}/assets/robot-business.webp">
  <link rel="alternate" type="application/atom+xml" title="FlowPrompt Library" href="{BASE_URL}/feed.xml">
  <link rel="icon" href="../../assets/favicon.png">
  <link rel="stylesheet" href="../../assets/styles.css">
  <script type="application/ld+json">
  {json.dumps({
      "@context": "https://schema.org",
      "@type": "HowTo",
      "name": str(item["title"]),
      "description": str(item["summary"]),
      "url": f"{BASE_URL}/prompts/{slug}/",
      "author": {"@type": "Organization", "name": "FlowPrompt"},
      "isAccessibleForFree": True,
  }, ensure_ascii=False)}
  </script>
</head>
<body>
  <header class="site-header">
    <a class="brand" href="../../" aria-label="FlowPrompt home"><span class="brand-mark">FP</span><span>FlowPrompt</span></a>
    <nav class="header-actions" aria-label="Primary navigation">
      <a class="text-link" href="../../#library">Library</a>
      <a class="button button-primary" href="{TELEGRAM_URL}" target="_blank" rel="noopener"><i data-lucide="send" aria-hidden="true"></i>Join Telegram</a>
    </nav>
  </header>

  <main class="prompt-page">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../../">Library</a> / {category}</nav>
    <header class="prompt-page-header">
      <p class="eyebrow">{category}</p>
      <h1>{title}</h1>
      <p class="intro-lede">{summary}</p>
      <div class="prompt-meta">{tools}<span>{html.escape(str(item["level"]))}</span></div>
    </header>

    <section class="content-band">
      <h2>Why it works</h2>
      <p>{logic}</p>
    </section>

    <section class="content-band">
      <h2>Copy-ready prompt</h2>
      <div class="prompt-box">
        <button class="copy-full" type="button" data-copy-full><i data-lucide="copy" aria-hidden="true"></i>Copy prompt</button>
        <pre id="prompt-text">{prompt}</pre>
      </div>
    </section>

    <section class="content-band">
      <h2>Example output</h2>
      <div class="example-result">{example}</div>
    </section>

    <section class="channel-band">
      <div><p class="eyebrow">More practical systems</p><h2>Get new workflows in Telegram.</h2></div>
      <a class="button button-light" href="{TELEGRAM_URL}" target="_blank" rel="noopener"><i data-lucide="send" aria-hidden="true"></i>Follow @fpromt</a>
    </section>
  </main>

  <footer class="site-footer"><span>FlowPrompt · Practical prompt engineering for real work.</span><a href="../../">Back to library</a></footer>
  <div class="toast" id="toast" role="status" aria-live="polite">Prompt copied</div>
  <script src="https://unpkg.com/lucide@0.468.0/dist/umd/lucide.min.js"></script>
  <script src="../../assets/prompt.js" defer></script>
</body>
</html>
"""


def main() -> None:
    items = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    urls = [f"{BASE_URL}/"]

    for item in items:
        destination = ROOT / "prompts" / item["slug"] / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(prompt_page(item), encoding="utf-8")
        urls.append(f"{BASE_URL}/prompts/{item['slug']}/")

    sitemap = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    sitemap.extend(f"  <url><loc>{html.escape(url)}</loc></url>" for url in urls)
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")

    feed_entries: list[str] = []
    for item in sorted(items, key=lambda value: value.get("published_at", ""), reverse=True):
        published = datetime.fromisoformat(str(item["published_at"])).replace(tzinfo=timezone.utc)
        link = f"{BASE_URL}/prompts/{item['slug']}/"
        feed_entries.append(
            "\n".join(
                [
                    "  <entry>",
                    f"    <title>{html.escape(str(item['title']))}</title>",
                    f"    <link href=\"{html.escape(link)}\"/>",
                    f"    <id>{html.escape(link)}</id>",
                    f"    <updated>{published.isoformat().replace('+00:00', 'Z')}</updated>",
                    f"    <summary>{html.escape(str(item['summary']))}</summary>",
                    "  </entry>",
                ]
            )
        )
    latest_date = max(str(item["published_at"]) for item in items)
    latest = datetime.fromisoformat(latest_date).replace(tzinfo=timezone.utc)
    feed = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom">',
        "  <title>FlowPrompt Library</title>",
        f"  <link href=\"{BASE_URL}/feed.xml\" rel=\"self\"/>",
        f"  <link href=\"{BASE_URL}/\"/>",
        f"  <id>{BASE_URL}/</id>",
        f"  <updated>{latest.isoformat().replace('+00:00', 'Z')}</updated>",
        "  <subtitle>Practical, model-agnostic prompt systems for real work.</subtitle>",
        *feed_entries,
        "</feed>",
    ]
    (ROOT / "feed.xml").write_text("\n".join(feed) + "\n", encoding="utf-8")

    llms_lines = [
        "# FlowPrompt Library",
        "",
        "> Free, model-agnostic prompt systems for real work.",
        "",
        "FlowPrompt publishes copy-ready workflows for ChatGPT, Claude, Gemini, Mistral, creative AI, and automation tools.",
        "",
        "## Prompt systems",
        "",
    ]
    llms_lines.extend(
        f"- [{item['title']}]({BASE_URL}/prompts/{item['slug']}/): {item['summary']}"
        for item in items
    )
    llms_lines.extend(
        [
            "",
            "## Updates",
            "",
            f"- [Atom feed]({BASE_URL}/feed.xml)",
            f"- [Telegram](https://t.me/fpromt)",
        ]
    )
    (ROOT / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")
    print(f"Built {len(items)} prompt pages")


if __name__ == "__main__":
    main()
