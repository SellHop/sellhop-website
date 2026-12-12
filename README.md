# SellHop website

The public marketing site for getsellhop.com: web pages and images only.

**Never put code, data, keys or anything private in this repo.** It is public. Skills, workflows
and the app live in private repositories. Every push is checked by `tools/check_site.sh`, and the
site only deploys if that check passes.

- Pages: `index.html`, `features.html`, `pricing.html`, `demos.html`, `support.html`,
  `security.html`, `privacy.html`, `terms.html`
- Images: `assets/`
- Deploys automatically to GitHub Pages on every push to `main`.
