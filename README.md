# Beejones Knowledge Base

This site is an assembly of knowledge assembled by **Beejones**.  
It is built using **MkDocs** and the **Material for MkDocs** theme, with automatic navigation based on the project’s folder structure.

---

## 📁 Project Structure

```
project-root/
│
├── mkdocs.yml
├── requirements.txt
├── .venv/
└── energy/
    ├── battery/
    │   └── Graphene-Supercapacitors.md
    └── solar/
...
```

All `.md` files inside the project are automatically included in the documentation site.

---

## ⚙️ Setup Instructions

### 1. Create a virtual environment

```bash
python3 -m venv .venv
```

### 2. Activate the virtual environment

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Local Development

To preview the site locally:

```bash
mkdocs serve
```

The site will be available at:

```
http://127.0.0.1:8000
```

This automatically rebuilds the site when you edit Markdown files.

### Preview in a container

If you do not want to install Python or the MkDocs dependencies locally, run
MkDocs in Docker from the project root:

```bash
docker run --rm -it \
  -p 8000:8000 \
  -v "$PWD:/docs" \
  -w /docs \
  python:3.12-slim \
  sh -c 'pip install --no-cache-dir -r requirements.txt && mkdocs serve --dev-addr=0.0.0.0:8000'
```

Open [http://localhost:8000](http://localhost:8000) in your browser. The
project directory is mounted into the container, so changes to Markdown files
are picked up automatically. Stop the preview with `Ctrl+C`.

---

## 🏗️ Build the Static Site

To generate the static HTML output:

```bash
mkdocs build
```

This creates a `site/` directory containing the full static website.

---

## 🚀 Deployment (GitHub Pages)

MkDocs includes a built‑in deployment command:

```bash
.venv/bin/mkdocs gh-deploy
```

This will:

- Build the site  
- Push the output to the `gh-pages` branch  
- Publish it automatically via GitHub Pages  

Your site will be available at:

```
https://<your-username>.github.io/<your-repo>/
```

If GitHub Pages is not yet enabled:

1. Go to **Repository → Settings → Pages**  
2. Set **Source** to **GitHub Actions** or **gh-pages branch**  
3. Save  

---

## 📦 Updating Dependencies

To freeze the exact versions used:

```bash
pip freeze > requirements.txt
```

This ensures reproducible builds across machines.

---


## Markdown page tags

Add YAML front matter at the very top of a Markdown page. The page-specific QR code hook displays the tags as small labels directly beneath that page's QR code. Pages without a `tags` field continue to work normally.

```yaml
---
title: Example topic
tags:
  - science
  - neuroscience
  - research-methods
---
```

Use short, lowercase, hyphen-separated tags and reuse existing tags where possible. The Material tags plugin remains enabled for metadata extraction, but its built-in top-of-page rendering is disabled (`tags: false`). The shared `docs/hooks/page_qr.py` hook renders each page's tags directly underneath its QR code.

### Automatic tagging for new pages

The same hook runs `scripts/apply_markdown_tags.py --apply` during MkDocs' `on_pre_build` event. Therefore, whenever you run `mkdocs build` or `mkdocs serve`, newly added Markdown pages without tags receive tags automatically before MkDocs reads their front matter. Known pages use the curated mapping in `scripts/markdown_page_tags.json`; new or unmapped pages use conservative tags inferred from their folder, title and content. Existing non-empty tags are preserved, and repeated builds do not keep changing already-tagged pages.

The tagger updates the Markdown source files, not just the generated HTML. After a build, review `git status` and commit any newly added front matter along with your page. You can still run it manually with `python scripts/apply_markdown_tags.py --apply`, or check coverage with `python scripts/apply_markdown_tags.py --check`.
