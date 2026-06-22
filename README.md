# FlowPrompt Library

Public, model-agnostic prompt systems for real work.

This repository contains only published editorial content and static website
assets. The private FlowPrompt automation code, credentials, logs, and internal
quality systems are intentionally excluded.

Live site: <https://madmaxru.github.io/flowprompt-library/>

Telegram: <https://t.me/fpromt>

Atom feed: <https://madmaxru.github.io/flowprompt-library/feed.xml>

AI-readable index: <https://madmaxru.github.io/flowprompt-library/llms.txt>

## Local preview

```bash
python -m http.server 4173
```

Open `http://localhost:4173`.

## Content

Prompt records live in `data/prompts.json`. Run `python scripts/build.py` after
editing the data to rebuild individual prompt pages and `sitemap.xml`.
