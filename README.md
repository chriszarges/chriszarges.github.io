# chriszarges.github.io

Personal site for Christopher Zarges, an IT student at Ensign College heading into IT support and cybersecurity.

The site is generated with plain Python (standard library only, nothing to install).

| File | What it does |
| --- | --- |
| `content.py` | Everything the site says: jobs, education, certifications, skills, featured repos |
| `build.py` | Turns `content.py` into `docs/index.html` |
| `assets/style.css` | Colors, fonts and layout |
| `assets/site.js` | Projects grid (pulls new public repos from GitHub on the live site) and the copy-email button |
| `docs/` | The built site that GitHub Pages serves |
| `docs/ad-domain-join/` | Hand-written case study page and screenshots. `build.py` doesn't touch it, so edit it directly |

## Update the site (Mac)

```
python3 build.py
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000 to preview, then commit and push. The change is live a minute or two later.

## Host on GitHub Pages

1. Create a public repo named `chriszarges.github.io` and push this folder to its `main` branch.
2. In the repo, open Settings > Pages. Set Source to "Deploy from a branch", branch `main`, folder `/docs`.
3. The site goes live at https://chriszarges.github.io.
