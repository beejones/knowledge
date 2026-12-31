"""Append a page-specific QR code and optional tags to the final HTML page.

The QR image is generated locally during the MkDocs build. This avoids relying
on browser JavaScript or a third-party QR-generation CDN at viewing time.
"""

from html import escape
import hashlib
import logging
from pathlib import Path
import posixpath
import subprocess
import sys
from urllib.parse import urljoin

import qrcode


_LOGGER = logging.getLogger("mkdocs")


def on_pre_build(config):
    """Add tags to newly created Markdown pages before MkDocs reads them.

    The tagging script is idempotent: pages that already have non-empty tags
    are left untouched. This makes tagging automatic for both `mkdocs build`
    and `mkdocs serve`.
    """
    docs_dir = Path(config["docs_dir"]).resolve()
    repo_root = docs_dir.parent
    tag_script = repo_root / "scripts" / "apply_markdown_tags.py"

    if not tag_script.is_file():
        raise FileNotFoundError(
            f"Markdown tag generator not found: {tag_script}. "
            "Apply the Knowledge Base tagging-generator patch first."
        )

    command = [
        sys.executable,
        str(tag_script),
        "--apply",
        "--docs-dir",
        str(docs_dir),
    ]
    _LOGGER.info("Checking Markdown pages for missing tags...")
    result = subprocess.run(
        command,
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
    )
    if result.stdout.strip():
        for line in result.stdout.splitlines():
            if line.startswith("UPDATE ") or line.startswith("Summary"):
                _LOGGER.info(line)
            elif line.startswith("  "):
                _LOGGER.info(line)
    if result.stderr.strip():
        _LOGGER.warning(result.stderr.strip())


def _page_tags(page):
    """Return normalized, non-empty page tags from Markdown front matter."""
    page_meta = getattr(page, "meta", None) or {}
    raw_tags = page_meta.get("tags", []) or []
    if isinstance(raw_tags, str):
        raw_tags = [part.strip() for part in raw_tags.split(",")]
    if not isinstance(raw_tags, (list, tuple, set)):
        return []

    result = []
    seen = set()
    for tag in raw_tags:
        if tag is None:
            continue
        label = str(tag).strip()
        key = label.casefold()
        if label and key not in seen:
            seen.add(key)
            result.append(label)
    return result


def _make_qr_image(page_url, page, config):
    """Generate a PNG in the site output and return its page-relative URL."""
    digest = hashlib.sha256(page_url.encode("utf-8")).hexdigest()[:20]
    filename = f"{digest}.png"
    qr_directory = Path(config["site_dir"]) / "assets" / "page-qr"
    qr_directory.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=6,
        border=4,
    )
    qr.add_data(page_url)
    qr.make(fit=True)
    qr.make_image(fill_color="#172033", back_color="#ffffff").save(
        qr_directory / filename
    )

    # The generated page may be nested several directories below the site root.
    page_path = page.url.split("?", 1)[0].split("#", 1)[0]
    if page_path.endswith("/"):
        page_directory = page_path.rstrip("/")
    else:
        page_directory = posixpath.dirname(page_path)
    page_directory = page_directory or "."
    return posixpath.relpath(
        posixpath.join("assets", "page-qr", filename), page_directory
    )


def on_post_page(output, page, config):
    """Insert the QR footer into the final rendered page, just before </article>."""
    if 'class="page-qr-footer"' in output:
        return output

    site_url = config.get("site_url")
    if not site_url:
        raise ValueError(
            "site_url must be configured in mkdocs.yml to generate absolute page QR codes"
        )

    page_url = urljoin(site_url.rstrip("/") + "/", page.url.lstrip("/"))
    qr_image_url = _make_qr_image(page_url, page, config)
    safe_url = escape(page_url, quote=True)
    safe_image_url = escape(qr_image_url, quote=True)

    tags = _page_tags(page)
    if tags:
        tags_html = (
            '<div class="page-qr-tags" aria-label="Page tags">'
            '<span class="page-qr-tags-label">Tags</span>'
            '<ul class="page-qr-tags-list">'
            + "".join(
                f'<li><span class="page-qr-tag">{escape(tag)}</span></li>'
                for tag in tags
            )
            + "</ul></div>"
        )
    else:
        tags_html = ""

    footer = f'''
<section class="page-qr-footer" aria-label="QR code for this page">
  <div class="page-qr-copy">
    <h2>Open this page on another device</h2>
    <p>Scan this page's unique QR code to open this exact page.</p>
    <a class="page-qr-url" href="{safe_url}">{escape(page_url)}</a>
  </div>
  <div class="page-qr-aside">
    {tags_html}
    <div class="page-qr-code">
      <img src="{safe_image_url}" width="144" height="144"
           alt="QR code linking to {safe_url}">
    </div>
  </div>
</section>'''

    # Put the footer inside the Markdown article, after its final content.
    article_end = output.lower().rfind("</article>")
    if article_end >= 0:
        return output[:article_end] + footer + output[article_end:]

    # Conservative fallback for a custom theme that does not use an article tag.
    body_end = output.lower().rfind("</body>")
    if body_end >= 0:
        return output[:body_end] + footer + output[body_end:]

    raise ValueError(
        f"Could not find </article> or </body> while adding QR footer for {page.file.src_uri}"
    )
