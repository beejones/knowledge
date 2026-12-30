# Append a page-specific QR code and optional tags to each rendered Markdown page.

from html import escape
from urllib.parse import urljoin


def _page_tags(page):
    # Return normalized, non-empty page tags from Markdown front matter.
    raw_tags = page.meta.get("tags", []) or []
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


def on_page_content(html, page, config, files):
    # Append this page's canonical QR code and its optional tags.
    site_url = config.get("site_url")
    if not site_url:
        raise ValueError(
            "site_url must be configured in mkdocs.yml to generate absolute page QR codes"
        )

    page_url = urljoin(site_url.rstrip("/") + "/", page.url)
    safe_url = escape(page_url, quote=True)
    tags = _page_tags(page)
    if tags:
        tags_html = (
            '<div class="page-tags-wrap" aria-label="Page tags">'
            '<span class="page-tags-label">Tags</span>'
            '<ul class="page-tags">'
            + "".join(f'<li><span class="page-tag">{escape(tag)}</span></li>' for tag in tags)
            + "</ul></div>"
        )
    else:
        tags_html = ""

    qr_block = f'''

<section class="page-qr-footer" aria-label="QR code for this page">
  <div class="page-qr-copy">
    <h2>Open this page on another device</h2>
    <p>Scan this QR code to open this exact page.</p>
    <a class="page-qr-url" href="{safe_url}">{escape(page_url)}</a>
  </div>
  <div class="page-qr-aside">
    <div class="page-qr-code" data-page-url="{safe_url}" role="img"
         aria-label="QR code linking to {escape(page_url, quote=True)}"></div>
    {tags_html}
  </div>
</section>'''
    return html + qr_block
