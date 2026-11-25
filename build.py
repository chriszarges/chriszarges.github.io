#!/usr/bin/env python3
"""Build the personal site from content.py.

Usage:
    python3 build.py            # writes docs/index.html
    python3 -m http.server 8000 --directory docs   # preview at http://localhost:8000

Only the Python standard library is used, so there is nothing to install.
"""

import json
from html import escape
from pathlib import Path

import content as c

ROOT = Path(__file__).parent
OUT_DIR = ROOT / "docs"  # GitHub Pages serves this folder

GITHUB_URL = f"https://github.com/{c.GITHUB}"

GITHUB_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 '
    "5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-"
    ".82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87."
    "51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2"
    ".82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51"
    ".56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21"
    '.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
)
LINKEDIN_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M0 1.15C0 .52.52 0 1.18 0h13.64C15.48 0 '
    "16 .52 16 1.15v13.7c0 .63-.52 1.15-1.18 1.15H1.18C.52 16 0 15.48 0 14.85V1.15zm4.94 12.24V6.17"
    "H2.54v7.22h2.4zM3.74 5.18c.84 0 1.36-.55 1.36-1.25-.02-.71-.52-1.25-1.34-1.25-.82 0-1.36.54-1.36"
    " 1.25 0 .7.52 1.25 1.33 1.25h.01zm4.91 8.21V9.36c0-.22.02-.43.08-.59.17-.43.57-.88 1.23-.88.87 0"
    " 1.22.66 1.22 1.64v3.86h2.4V9.25c0-2.22-1.18-3.25-2.76-3.25-1.3 0-1.86.72-2.18 1.21v.03h-.02l.02"
    '-.03V6.17h-2.4c.03.68 0 7.22 0 7.22h2.4z"/></svg>'
)

FONTS = (
    "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;"
    "12..96,700;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:"
    "wght@400;500&display=swap"
)


def e(text):
    """Escape text for HTML."""
    return escape(str(text), quote=True)


def chips(items, tag="span"):
    return "".join(f'<{tag} class="chip">{e(i)}</{tag}>' for i in items)


def external(href, label, cls="btn", icon=""):
    return f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener">{icon}{e(label)}</a>'


def section(anchor, eyebrow, title, body, intro=""):
    intro_html = f"<p>{e(intro)}</p>" if intro else ""
    return f"""
<section class="block" id="{anchor}">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">{e(eyebrow)}</p>
      <h2>{e(title)}</h2>
      {intro_html}
    </div>
    {body}
  </div>
</section>"""


def nav():
    links = [("story", "Story"), ("experience", "Experience"), ("education", "Education"),
             ("projects", "Projects"), ("contact", "Contact")]
    items = "".join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in links)
    return f"""
<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="brand" href="#top">{e(c.SHORT_NAME)}<span>.</span></a>
    <ul>{items}</ul>
  </div>
</nav>"""


def hero():
    rows = []
    for label, value, pill in c.TICKET:
        value_html = f'<span class="pill {pill}">{e(value)}</span>' if pill else e(value)
        rows.append(f"<dt>{e(label)}</dt><dd>{value_html}</dd>")
    figures = "".join(
        f'<div class="fig"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in c.FIGURES
    )
    return f"""
<header class="hero" id="top">
  <div class="wrap">
    <div>
      <p class="eyebrow">{e(c.TAGLINE)}</p>
      <h1>{c.HEADLINE}</h1>
      <p class="lede">{e(c.LEDE)}</p>
      <div class="cta">
        <a class="btn primary" href="#contact">Get in touch</a>
        {external(GITHUB_URL, "GitHub", icon=GITHUB_ICON)}
        {external(c.LINKEDIN, "LinkedIn", icon=LINKEDIN_ICON)}
      </div>
    </div>
    <aside class="ticket" aria-label="Job search status">
      <header><span>TICKET #CZ-2026</span><span>Help desk</span></header>
      <dl>{"".join(rows)}</dl>
    </aside>
  </div>
</header>
<div class="figures" aria-label="At a glance">
  <div class="wrap">{figures}</div>
</div>"""


def story():
    paragraphs = "".join(f"<p>{e(p)}</p>" for p in c.STORY)
    body = f"""<div class="story">
      <div class="body">{paragraphs}</div>
      <p class="quote">{e(c.STORY_QUOTE)}</p>
    </div>"""
    return section("story", "The pivot", c.STORY_TITLE, body)


def experience():
    roles = []
    for job in c.EXPERIENCE:
        now = '<span class="now">● Current</span>' if job.get("current") else ""
        points = "".join(f"<li>{e(p)}</li>" for p in job["points"])
        roles.append(f"""
      <li class="role">
        <div class="when">{e(job["dates"])}{now}</div>
        <div>
          <h3>{e(job["title"])}</h3>
          <p class="org">{e(job["org"])}</p>
          <ul>{points}</ul>
          <div class="it-terms"><span class="label">In IT terms</span>{chips(job["it_terms"])}</div>
        </div>
      </li>""")
    body = f'<ol class="timeline" reversed>{"".join(roles)}</ol>'
    return section("experience", "Experience", "Every role, translated into IT", body,
                   "Each job below shows what I did and the IT skill it maps to.")


def education():
    edu = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in c.EDUCATION)
    certs = "".join(f"<li><span>{e(n)}</span><small>{e(s)}</small></li>"
                    for n, s in c.CERTIFICATIONS)
    body = f"""<div class="two">
      <div class="panel"><h3>{e(c.SCHOOL)}</h3><dl class="kv">{edu}</dl></div>
      <div class="panel"><h3>Certifications &amp; training</h3><ul class="certs">{certs}</ul></div>
    </div>"""
    return section("education", "Education & certifications", "Building the technical foundation", body)


def projects():
    body = f"""<div class="repos" id="repos"></div>
    <p class="repos-note">See everything on {external(GITHUB_URL, "GitHub", cls="")}.</p>"""
    return section("projects", f"Projects · github.com/{c.GITHUB}", "What I'm building", body,
                   "Personal builds plus coursework and labs from my IT program. This list grows as I publish new work on GitHub.")


def skills():
    groups = "".join(f"<div><h3>{e(name)}</h3><ul>{chips(items, 'li')}</ul></div>"
                     for name, items in c.SKILLS.items())
    return section("skills", "Skills", "Toolkit", f'<div class="skills">{groups}</div>')


def contact():
    return f"""
<section class="contact" id="contact">
  <div class="wrap">
    <div>
      <p class="eyebrow">Contact</p>
      <h2>Let's talk.</h2>
      <p>{e(c.CONTACT_BLURB)}</p>
    </div>
    <div class="links">
      <div class="email-row"><code id="email">{e(c.EMAIL)}</code><button class="copy" id="copy-email" type="button">Copy</button></div>
      <a class="btn primary" href="mailto:{e(c.EMAIL)}">Email me</a>
      {external(c.LINKEDIN, "LinkedIn")}
      {external(GITHUB_URL, "GitHub")}
    </div>
  </div>
</section>
<footer>
  <div class="wrap"><span>© <span id="year">2026</span> {e(c.NAME)}</span><span>Built with Python</span></div>
</footer>"""


def site_data():
    data = {"github": c.GITHUB, "featured": c.FEATURED_REPOS, "hidden": c.HIDDEN_REPOS}
    # "</" is escaped so the JSON can never close the script tag early.
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def page():
    css = (ROOT / "assets" / "style.css").read_text(encoding="utf-8")
    js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
    description = f"{c.NAME}: IT student at Ensign College pursuing IT support and cybersecurity."
    body = nav() + hero() + story() + experience() + education() + projects() + skills() + contact()
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(c.NAME)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{e(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<style>
{css}
</style>
</head>
<body>
{body}
<script type="application/json" id="site-data">{site_data()}</script>
<script>
{js}
</script>
</body>
</html>
"""


def main():
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "index.html").write_text(page(), encoding="utf-8")
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")  # serve files as-is
    print(f"Built {OUT_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
