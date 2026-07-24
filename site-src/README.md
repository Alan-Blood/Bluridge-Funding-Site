# Summit Community Site — Deployment Package

Static, self-contained site (HTML/CSS/JS, no build step). Open in Claude Code and
start from **CLAUDE.md**, then `docs/PROJECT-HANDOFF-OVERVIEW.md`.

## Run locally
Serve `pages/` over HTTP so the pages can fetch pricing-config.json:
    cd pages && python3 -m http.server 8080
Then open http://localhost:8080/landing-page-prototype.html

## Structure
- pages/   deployable site (entry: landing-page-prototype.html) + assets/ + pricing-config.json
- ops/     admin-pricing.html (internal, behind auth) + config schema
- articles/ 13 SEO/GEO articles + /assistance copy (markdown)
- docs/    handoff overview, audit, SEO/GEO review, disclosure framework, research

## Notes
- Brand font (Rajdhani) loads from Google Fonts; self-host for production if desired.
- Deploys cleanly to Cloudflare Pages / Netlify / any static host. Lead capture +
  admin auth need a Worker/function (see docs).
