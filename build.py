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

FONT_FILES = ["archivo-latin.woff2"]  # self-hosted in docs/fonts; preloaded for the first paint


def e(text):
    """Escape text for HTML."""
    return escape(str(text), quote=True)


def external(href, label, cls=""):
    cls_attr = f' class="{cls}"' if cls else ""
    return f'<a{cls_attr} href="{e(href)}" target="_blank" rel="noopener">{e(label)}</a>'


def unit(anchor, label, body, cls=""):
    """One section of the page: its plain name in the left label column, content on the right."""
    return f"""
<section class="unit {cls}" id="{anchor}" aria-labelledby="{anchor}-label">
  <div class="label"><div class="plate"><h2 id="{anchor}-label">{e(label)}</h2><span class="u" aria-hidden="true"></span></div></div>
  <div class="body">{body}</div>
</section>"""


def nav():
    links = [("story", "Story"), ("experience", "Experience"), ("education", "Education"),
             ("projects", "Projects"), ("contact", "Contact")]
    items = "".join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in links)
    return f"""
<nav class="nav" aria-label="Main">
  <a class="brand" href="#top">{e(c.SHORT_NAME)}</a>
  <ul>{items}</ul>
</nav>"""


def photo():
    if (OUT_DIR / c.PHOTO).exists():
        return f'<img src="{e(c.PHOTO)}" alt="{e(c.PHOTO_ALT)}" width="480" height="600">'
    # Empty frame until docs/photo.jpg exists (see PHOTO in content.py).
    return '<span class="photo-empty" aria-hidden="true"></span>'


def resume_link(cls=""):
    """A "Résumé" link, shown only once docs/resume.pdf (RESUME in content.py) exists."""
    name = getattr(c, "RESUME", "")
    if not name or not (OUT_DIR / name).exists():
        return ""
    cls_attr = f' class="{cls}"' if cls else ""
    return f'<a{cls_attr} href="{e(name)}" target="_blank" rel="noopener">Résumé (PDF)</a>'


def hero():
    figures = "".join(
        f'<div class="fig"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in c.FIGURES
    )
    return f"""
<header class="unit hero" id="top">
  <figure class="photo">{photo()}</figure>
  <div class="intro">
    <h1>{e(c.NAME)}</h1>
    <p class="tagline">{e(c.TAGLINE)}</p>
    <p class="headline">{c.HEADLINE}</p>
    <p class="lede">{e(c.LEDE)}</p>
    <p class="cta">
      <a class="btn" href="mailto:{e(c.EMAIL)}">Email me</a>
      {external(c.LINKEDIN, "LinkedIn")}
      {external(GITHUB_URL, "GitHub")}
      {resume_link()}
    </p>
  </div>
  <div class="figures" role="group" aria-label="At a glance">{figures}</div>
</header>"""


def story():
    paragraphs = "".join(f"<p>{e(p)}</p>" for p in c.STORY)
    body = f"""<h3 class="lead-title">{e(c.STORY_TITLE)}</h3>
    <div class="prose">{paragraphs}</div>
    {f'<blockquote class="quote"><p>{e(c.STORY_QUOTE)}</p></blockquote>' if c.STORY_QUOTE else ""}"""
    return unit("story", "Story", body)


def experience():
    roles = []
    for job in c.EXPERIENCE:
        now = '<span class="now">Now</span>' if job.get("current") else ""
        points = "".join(f"<li>{e(p)}</li>" for p in job["points"])
        terms = ", ".join(e(t) for t in job.get("it_terms", []))
        carries = f'<p class="carries"><b>Carries over</b> {terms}</p>' if terms else ""
        roles.append(f"""
      <li class="job">
        <p class="when">{e(job["dates"])}{now}</p>
        <div>
          <h3>{e(job["title"])}</h3>
          <p class="org">{e(job["org"])}</p>
          <ul>{points}</ul>
          {carries}
        </div>
      </li>""")
    body = f"""<p class="intro-line">Each job below shows what I did and the IT skill it maps to.</p>
    <ol class="jobs" reversed>{"".join(roles)}</ol>"""
    return unit("experience", "Experience", body)


def education():
    edu = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in c.EDUCATION)
    certs = "".join(f"<li><span>{e(n)}</span><small>{e(s)}</small></li>"
                    for n, s in c.CERTIFICATIONS)
    body = f"""<div class="cols">
      <div><h3>{e(c.SCHOOL)}</h3><dl class="kv">{edu}</dl></div>
      <div><h3>Certifications &amp; training</h3><ul class="certs">{certs}</ul></div>
    </div>"""
    return unit("education", "Education", body)


def projects():
    body = f"""<p class="intro-line">Personal builds plus coursework and labs from my IT program. This list grows as I publish new work on {external(GITHUB_URL, f"github.com/{c.GITHUB}")}.</p>
    <div class="repos" id="repos"></div>"""
    return unit("projects", "Projects", body)


def skills():
    groups = "".join(
        f"<div><h3>{e(name)}</h3><ul>{''.join(f'<li>{e(i)}</li>' for i in items)}</ul></div>"
        for name, items in c.SKILLS.items())
    return unit("skills", "Skills", f'<div class="cols three">{groups}</div>')


def contact():
    body = f"""<p class="intro-line">{e(c.CONTACT_BLURB)}</p>
    <p class="email-row"><a class="email" id="email" href="mailto:{e(c.EMAIL)}">{e(c.EMAIL)}</a><button class="copy" id="copy-email" type="button">Copy</button></p>
    <p class="other-links">{external(c.LINKEDIN, "LinkedIn")}{external(GITHUB_URL, f"github.com/{c.GITHUB}")}{resume_link()}</p>"""
    return unit("contact", "Contact", body, "last") + f"""
<footer class="foot"><span>© <span id="year">2026</span> {e(c.NAME)}</span><span>Built with Python</span></footer>"""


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
<meta name="theme-color" content="#f6f7f5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121518" media="(prefers-color-scheme: dark)">
<meta name="description" content="{e(description)}">
{"".join(f'<link rel="preload" href="fonts/{f}" as="font" type="font/woff2" crossorigin>' for f in FONT_FILES)}
<style>
{css}
</style>
</head>
<body>
<div class="rack">
{body}
</div>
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
