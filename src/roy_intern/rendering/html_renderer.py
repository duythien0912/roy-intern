from __future__ import annotations

from html import escape
from typing import Optional

from roy_intern.models import BusinessProfile, GeneratedSite, SiteStrategy


def _paragraph(text: Optional[str]) -> str:
    if not text:
        return ""
    return f"<p>{escape(text)}</p>"


def render_html_site(profile: BusinessProfile, strategy: SiteStrategy) -> GeneratedSite:
    name = profile.identity.get("name") or "Business"
    category = profile.identity.get("category") or "Local business"
    about_block = strategy.content_blocks.get("about", {})
    contact_block = strategy.content_blocks.get("contact", {})
    services_block = strategy.content_blocks.get("services", {})
    services_items = services_block.get("items") or []
    services_html = ""
    if services_items:
        items = "".join(f"<li>{escape(item.get('name', 'Service'))}</li>" for item in services_items)
        services_html = f"<section><h2>Services</h2><ul>{items}</ul></section>"

    html = f"""<!doctype html>
<html lang=\"en\">
  <head>
    <meta charset=\"utf-8\" />
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
    <title>{escape(strategy.seo_framing.get('title', name))}</title>
    <style>
      :root {{ color-scheme: light; }}
      body {{ font-family: Arial, sans-serif; margin: 0; color: #111827; background: #f9fafb; }}
      main {{ max-width: 960px; margin: 0 auto; padding: 48px 20px; }}
      section {{ background: white; border-radius: 16px; padding: 24px; margin-bottom: 20px; }}
      h1, h2 {{ margin-top: 0; }}
      a {{ color: #2563eb; }}
    </style>
  </head>
  <body>
    <main>
      <section>
        <h1>{escape(name)}</h1>
        {_paragraph(strategy.hero_angle)}
        {_paragraph(strategy.value_proposition)}
      </section>
      <section>
        <h2>{escape(about_block.get('title', 'About'))}</h2>
        {_paragraph(about_block.get('body'))}
        {_paragraph(category)}
      </section>
      {services_html}
      <section>
        <h2>{escape(contact_block.get('title', 'Contact'))}</h2>
        {_paragraph(contact_block.get('address'))}
        {_paragraph(contact_block.get('phone'))}
        {_paragraph(contact_block.get('website'))}
      </section>
    </main>
  </body>
</html>
"""
    return GeneratedSite(
        html=html,
        metadata={"title": strategy.seo_framing.get("title", name)},
        section_presence={
            "hero": True,
            "about": True,
            "services": bool(services_items),
            "contact": True,
        },
    )
