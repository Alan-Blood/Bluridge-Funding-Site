#!/usr/bin/env python3
"""Assemble the Summit community landing site into a Render-ready static web root.

Reads the extracted prototype, substitutes demo values for [bracket] placeholders,
converts the markdown guides to branded HTML, fixes internal links, and writes
everything into <repo>/public (plus /ops for the internal admin tool).
"""
import os, re, shutil, html
import markdown

import pathlib
_HERE = pathlib.Path(__file__).resolve().parent
SRC = str(_HERE)                 # site-src/ holds the source (pages/, articles/, ops/)
REPO = str(_HERE.parent)         # repo root; public/ is written here
OUT = os.path.join(REPO, "public")
ART_OUT = OUT  # articles live at web root next to index.html (matches existing relative links)

# ---- Demo identity (keeps the "prototype/sample data" ribbon; nothing here is a real listing) ----
REPLACE = {
    "[Community Name]": "Harvest Point",
    "[COMMUNITY NAME]": "Harvest Point",
    "[community-slug]": "harvest-point",
    "[Builder Name]": "Cornerstone Homes",
    "[Builder]": "Cornerstone Homes",
    "[Listing Agent Name]": "Jordan Avery",
    "[Brokerage Name]": "Wasatch Front Realty",
    "[00000]": "SAMPLE",
    "[Street Address]": "1450 W Harvest Point Way",
    "[City]": "West Haven",
    "[Zip]": "84401",
    "[Elementary]": "West Haven Elementary",
    "[Jr High]": "Rocky Mountain Jr High",
    "[High School]": "Fremont High",
    "[Tour Provider]": "NterNow",
    "[agent phone — set at launch]": "(801) 555-0123 (sample)",
    "[contact]": "(801) 555-0123 (sample)",
    "[DATE]": "July 2026",
    "[MONTH YEAR]": "July 2026",
    # link-text-only placeholders in the guides -> render as plain text
    "[Utah Housing Corporation]": "Utah Housing Corporation",
    "[UHC program FAQ]": "the UHC program FAQ",
    "[UHC SB240]": "Utah Housing (SB240)",
    "[UDVMA grant]": "the UDVMA first-time buyer grant",
    "[Chenoa Fund]": "the Chenoa Fund",
    "[Weber Housing Authority]": "the Weber Housing Authority",
    "[Davis County homeownership assistance]": "Davis County homeownership assistance",
}

def sub(text):
    for k, v in REPLACE.items():
        text = text.replace(k, v)
    return text

def fix_links(text):
    # article-N-*.md  ->  article-N-*.html  (landing page guide links + FAQ)
    text = re.sub(r'(article-[0-9][0-9a-z-]*)\.md', r'\1.html', text)
    # calculators link back to the prototype filename -> canonical index
    text = text.replace('href="landing-page-prototype.html"', 'href="index.html"')
    return text

def remove_placeholder_samecas(text):
    # Drop the four placeholder social-profile URLs from JSON-LD sameAs so the
    # structured data stays valid (only the real NMLS URL remains).
    for line in ['        "[Google Business Profile URL]",\n',
                 '        "[Facebook URL]",\n',
                 '        "[YouTube channel URL]",\n',
                 '        "[LinkedIn URL]"\n']:
        text = text.replace(line, '')
    # the nmls line above the removed block had a trailing comma -> fix it
    text = text.replace(
        '"https://www.nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/1790749",\n      ],',
        '"https://www.nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/1790749"\n      ],')
    return text

FAVICON_LINK = '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'

def add_favicon(text):
    if 'rel="icon"' in text:
        return text
    return text.replace('<head>', '<head>\n' + FAVICON_LINK, 1)

def process_html(text):
    return add_favicon(fix_links(sub(remove_placeholder_samecas(text))))

# ---------------------------------------------------------------- reset output
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

# ---------------------------------------------------------------- landing page -> index.html
with open(os.path.join(SRC, "pages/landing-page-prototype.html"), encoding="utf-8") as f:
    landing = process_html(f.read())

# Surface all 13 guides from the landing page (template shipped with only 6 linked,
# leaving 7 articles orphaned). Append the rest to the guides grid.
EXTRA_GUIDES = (
    '      <a class="guide" href="article-7-monthly-cost-389k-townhome.html"><b>What a $389,000 townhome actually costs per month</b><span>PITI + HOA + everything, with real Weber County numbers.</span></a>\n'
    '      <a class="guide" href="article-8-rent-vs-buy-ogden-2026.html"><b>Rent vs. buy in Ogden–Clearfield, 2026</b><span>The break-even math for renters paying $1,600+.</span></a>\n'
    '      <a class="guide" href="article-10-credit-score-utah-first-home.html"><b>What credit score do you need to buy your first home?</b><span>FHA, Utah Housing, and conventional minimums in 2026.</span></a>\n'
    '      <a class="guide" href="article-11-new-construction-timeline-utah.html"><b>How long does buying a new townhome take?</b><span>The Utah timeline from pre-approval to keys.</span></a>\n'
    '      <a class="guide" href="article-12-16-questions-new-townhome.html"><b>16 questions to ask before buying a new townhome</b><span>From a Utah lender who’s seen it go wrong.</span></a>\n'
    '      <a class="guide" href="article-13-moving-to-ogden-2026.html"><b>Moving to Ogden in 2026: pros, cons &amp; what $400k buys</b><span>From the people who lend here.</span></a>\n'
)
anchor = ('      <a class="guide" href="article-6-weber-davis-first-time-buyer-programs.html">'
          '<b>Every first-time buyer program in Weber &amp; Davis County (2026)</b>'
          '<span>Own in Ogden, UHC FirstHome, Chenoa — and which ones stack.</span></a>\n')
landing = landing.replace(anchor, anchor + EXTRA_GUIDES, 1)

with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(landing)

# ---------------------------------------------------------------- calculators + config + assets
for name in ["buydown-comparison-calculator.html", "rent-vs-own-calculator.html",
             "dpa-impact-calculator.html"]:
    with open(os.path.join(SRC, "pages", name), encoding="utf-8") as f:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as g:
            g.write(process_html(f.read()))

shutil.copy(os.path.join(SRC, "pages/pricing-config.json"), os.path.join(OUT, "pricing-config.json"))
shutil.copytree(os.path.join(SRC, "pages/assets"), os.path.join(OUT, "assets"))

# ---------------------------------------------------------------- ops (internal admin tool)
ops_out = os.path.join(REPO, "public", "ops")
os.makedirs(ops_out, exist_ok=True)
for name in ["admin-pricing.html", "pricing-config.json", "pricing-config.schema.json"]:
    with open(os.path.join(SRC, "ops", name), encoding="utf-8") as f:
        data = f.read()
    if name.endswith(".html"):
        data = process_html(data)
    with open(os.path.join(ops_out, name), "w", encoding="utf-8") as g:
        g.write(data)

# ---------------------------------------------------------------- guides: markdown -> HTML
ARTICLE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<title>{title} | Summit Home Loans</title>
<meta name="description" content="{desc}">
<style>
  :root{{--navy:#1B3A5C;--navy-2:#254B73;--navy-3:#0F2740;--blue:#1256C4;--blue-dark:#0C43A0;--lime:#A8C820;
    --ink:#1c2733;--ink-2:#4a5a6a;--ink-3:#5d6b78;--surface:#fcfcfb;--card:#fff;--line:#e4e7ea;--soft:#f3f6f9;--radius:16px;
    --display:'Rajdhani',system-ui,-apple-system,BlinkMacSystemFont,sans-serif}}
  *{{box-sizing:border-box;margin:0;padding:0}}
  html{{scroll-behavior:smooth}}
  body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--surface);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}}
  .wrap{{max-width:760px;margin:0 auto;padding:0 20px}}
  .demo-ribbon{{background:#6b5310;color:#fff;text-align:center;font-size:11px;letter-spacing:.08em;padding:4px}}
  .hdr{{position:sticky;top:0;z-index:50;background:var(--navy);color:#fff;box-shadow:0 2px 10px rgba(15,30,50,.25)}}
  .hdr .wrap{{max-width:1080px;display:flex;align-items:center;justify-content:space-between;padding-top:10px;padding-bottom:10px;gap:10px}}
  .logo{{display:flex;align-items:center;gap:11px;text-decoration:none}}
  .logo .logomark{{width:30px;height:auto;flex:none;color:#fff}}
  .logo .wm{{font-family:var(--display);font-weight:700;font-size:21px;letter-spacing:.16em;line-height:.82;text-transform:uppercase;color:#fff}}
  .logo .wm small{{display:block;font-weight:500;font-size:7.5px;letter-spacing:.3em;color:#c8d3de;margin-top:3px}}
  .btn{{display:inline-block;border:none;border-radius:12px;font-weight:700;cursor:pointer;text-decoration:none;text-align:center;background:var(--blue);color:#fff;padding:12px 18px;font-size:14.5px}}
  .btn:hover{{background:var(--blue-dark)}}
  .crumb{{font-size:12.5px;color:var(--ink-3);padding:18px 0 0}}
  .crumb a{{color:var(--navy-2);text-decoration:none}}
  article{{padding:8px 0 40px}}
  article h1{{font-family:var(--display);font-size:clamp(26px,4.4vw,36px);line-height:1.15;color:var(--navy);letter-spacing:-.01em;margin:14px 0 6px}}
  article h2{{font-family:var(--display);font-size:clamp(20px,3vw,25px);color:var(--navy);margin:30px 0 8px}}
  article h3{{font-size:18px;color:var(--navy-2);margin:22px 0 6px}}
  article p{{margin:12px 0;color:var(--ink)}}
  article em:first-child{{color:var(--ink-3)}}
  article a{{color:var(--blue-dark);font-weight:600}}
  article ul,article ol{{margin:12px 0 12px 22px}}
  article li{{margin:6px 0}}
  article strong{{color:var(--navy)}}
  article blockquote{{border-left:4px solid var(--lime);background:var(--soft);margin:16px 0;padding:12px 16px;border-radius:0 10px 10px 0;color:var(--ink-2)}}
  .tablewrap{{overflow-x:auto;margin:16px 0}}
  article table{{border-collapse:collapse;width:100%;font-size:14px;min-width:440px}}
  article th,article td{{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}}
  article thead th{{background:var(--navy);color:#fff;font-weight:600}}
  article tbody tr:nth-child(even){{background:var(--soft)}}
  .byline{{font-size:13px;color:var(--ink-3);border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:6px}}
  .cta{{background:var(--navy);color:#fff;border-radius:var(--radius);padding:24px;margin:34px 0 0;text-align:center}}
  .cta b{{font-family:var(--display);font-size:20px;display:block;margin-bottom:6px}}
  .cta p{{color:#c8d3de;font-size:14px;margin:0 0 14px}}
  .cta .btn{{background:var(--lime);color:var(--navy-3)}}
  .cta .btn:hover{{background:#96b31c}}
  footer{{background:#10202f;color:#93a3b2;font-size:12px;padding:26px 0}}
  footer .wrap{{max-width:1080px}}
  footer a{{color:#c8d3de}}
  footer p{{margin-bottom:8px;max-width:100ch}}
  a:focus-visible,summary:focus-visible,.btn:focus-visible{{outline:3px solid var(--lime);outline-offset:2px}}
</style>
</head>
<body>
<div class="demo-ribbon">PROTOTYPE &mdash; community name, pricing &amp; agent details are placeholder sample data</div>
<header class="hdr">
  <div class="wrap">
    <a class="logo" href="index.html">
      <svg class="logomark" viewBox="0 0 280 132" aria-hidden="true">
        <g fill="none" stroke="currentColor" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
          <path d="M14 118 L74 54 L104 86 L140 40 L176 86 L206 50 L266 118"/>
          <path d="M103 85 L140 49 L177 85" stroke-width="9"/>
          <path d="M103 85 L94 94 M177 85 L186 94"/>
        </g>
        <g fill="none" stroke="currentColor">
          <rect x="128" y="88" width="24" height="24" rx="1.5" stroke-width="6"/>
          <path d="M140 88 V112 M128 100 H152" stroke-width="4"/>
        </g>
      </svg>
      <span class="wm">SUMMIT<small>HOME&nbsp;LOANS</small></span>
    </a>
    <a class="btn" href="tel:8016785347">Call/Text Dillan</a>
  </div>
</header>
<main class="wrap">
  <div class="crumb"><a href="index.html">&larr; Harvest Point</a> &nbsp;/&nbsp; First-time buyer guides</div>
  <article>
{body}
    <div class="cta">
      <b>Want your real numbers?</b>
      <p>Same-day pre-approvals. Every Utah assistance program checked. No cost, no obligation.</p>
      <a class="btn" href="tel:8016785347">Call or text Dillan &mdash; 801-678-5347</a>
    </div>
  </article>
</main>
<footer>
  <div class="wrap">
    <p>Educational information only; not financial advice, an offer of credit, or a commitment to lend. Program details, rates, and figures are estimates as of the date shown and may change. Not all applicants will qualify.</p>
    <p>Summit Home Loans, LLC &middot; NMLS #1790749 &middot; Licensed in Utah &middot; <a href="https://www.nmlsconsumeraccess.org" rel="noopener">www.nmlsconsumeraccess.org</a> &middot; Dillan Lewis, NMLS #1337516 &middot; Equal Housing Opportunity. &copy; 2026 Summit Home Loans, LLC.</p>
  </div>
</footer>
</body>
</html>
"""

md = markdown.Markdown(extensions=["extra", "sane_lists", "smarty"])

def first_paragraph_text(md_text):
    for line in md_text.splitlines():
        s = line.strip()
        if s and not s.startswith("#") and not s.startswith("*By"):
            # strip markdown emphasis/links for the meta description
            s = re.sub(r'\*\*?([^*]+)\*\*?', r'\1', s)
            s = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', s)
            return s[:300]
    return "First-time homebuyer guidance for northern Utah from Summit Home Loans."

article_files = sorted(
    [f for f in os.listdir(os.path.join(SRC, "articles")) if re.match(r'article-\d', f)],
    key=lambda n: int(re.match(r'article-(\d+)', n).group(1)))

for fn in article_files:
    with open(os.path.join(SRC, "articles", fn), encoding="utf-8") as f:
        raw = f.read()
    raw = fix_links(sub(raw))
    title = raw.splitlines()[0].lstrip("# ").strip()
    desc = html.escape(first_paragraph_text(raw), quote=True)
    md.reset()
    body_html = md.convert(raw)
    # make wide tables horizontally scrollable on mobile
    body_html = body_html.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    page = ARTICLE_TEMPLATE.format(title=html.escape(title), desc=desc, body=body_html)
    out_name = fn.rsplit(".", 1)[0] + ".html"
    with open(os.path.join(ART_OUT, out_name), "w", encoding="utf-8") as g:
        g.write(page)

# ---------------------------------------------------------------- favicon (brand mark)
FAVICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <rect width="100" height="100" rx="18" fill="#1B3A5C"/>
  <g fill="none" stroke="#A8C820" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
    <path d="M16 76 L40 44 L54 60 L68 40 L84 76"/>
  </g>
  <rect x="44" y="58" width="14" height="16" rx="1" fill="none" stroke="#fff" stroke-width="4.5"/>
</svg>
'''
with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
    f.write(FAVICON_SVG)

# ---------------------------------------------------------------- robots.txt
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\nDisallow: /ops/\n")

# ---------------------------------------------------------------- 404 page
NOT_FOUND = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>Page not found | Summit Home Loans</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&display=swap" rel="stylesheet">
<style>
  :root{--navy:#1B3A5C;--navy-3:#0F2740;--lime:#A8C820;--display:'Rajdhani',system-ui,sans-serif}
  *{box-sizing:border-box;margin:0;padding:0}
  body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;min-height:100vh;display:flex;align-items:center;justify-content:center;
       background:linear-gradient(160deg,var(--navy) 0%,var(--navy-3) 80%);color:#fff;text-align:center;padding:24px}
  .card{max-width:460px}
  .big{font-family:var(--display);font-weight:700;font-size:84px;line-height:1;color:var(--lime);letter-spacing:.04em}
  h1{font-family:var(--display);font-weight:600;font-size:24px;margin:6px 0 10px}
  p{color:#c8d3de;font-size:15px;margin-bottom:22px}
  a{display:inline-block;background:var(--lime);color:var(--navy-3);text-decoration:none;font-weight:700;border-radius:12px;padding:13px 22px}
</style>
</head>
<body>
  <div class="card">
    <div class="big">404</div>
    <h1>That page took a different exit.</h1>
    <p>We couldn't find what you were looking for &mdash; but the community, the calculators, and the guides are all one tap away.</p>
    <a href="/index.html">Back to Harvest Point &rarr;</a>
  </div>
</body>
</html>
"""
with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(NOT_FOUND)

print("Built:", len(os.listdir(OUT)), "entries in", OUT)
print("Articles:", len([f for f in os.listdir(OUT) if f.startswith('article-')]))
