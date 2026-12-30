"""Append a page-specific QR code to every Markdown page rendered by MkDocs."""

from urllib.parse import urljoin


def on_page_content(html, page, config, files):
    """Append a QR block whose target is this page's canonical published URL."""
    site_url = config.get("site_url")
    if not site_url:
        raise ValueError(
            "site_url must be configured in mkdocs.yml to generate absolute page QR codes"
        )

    page_url = urljoin(site_url.rstrip("/") + "/", page.url)
    qr_block = f'''\n\n<section class="page-qr-footer" aria-label="QR code for this page">
  <div class="page-qr-copy">
    <h2>Open this page on another device</h2>
    <p>Scan this QR code to open this exact page.</p>
    <a class="page-qr-url" href="{page_url}">{page_url}</a>
  </div>
  <div class="page-qr-code" data-page-url="{page_url}" role="img"
       aria-label="QR code linking to {page_url}"></div>
</section>'''
    return html + qr_block
