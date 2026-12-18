#!/usr/bin/env python3
"""ToolNest static site generator (optional).
Usage:  python3 dev/build.py [--domain https://your-domain.com]
Regenerates every HTML page, sitemap.xml and robots.txt in the project root.
Tool code lives in dev/tools_*.py. Shared CSS/JS are plain files in assets/."""
import argparse, html, json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from tools_a import TOOLS_A
from tools_b import TOOLS_B
from tools_c import TOOLS_C
from tools_d import TOOLS_D

ap = argparse.ArgumentParser()
ap.add_argument('--domain', default='https://toolnest-80y.pages.dev')
DOMAIN = ap.parse_args().domain.rstrip('/')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = datetime.date.today().isoformat()
BRAND = 'ToolNest'
e = html.escape

CATS = [
 ('image-tools', 'Image Tools', 'Compress, resize, convert and combine images.',
  'Free image tools that run in your browser. Compress photos, change their size, convert between PNG, JPEG and WebP, or combine pictures into a PDF.',
  'Free Image Tools – Compress, Resize, Convert | ToolNest',
  'Free online image tools: compress, resize, convert PNG, JPEG and WebP, and turn images into PDF. Private, in your browser.',
  'Images are processed locally using your browser, so photos are never uploaded. That makes these tools suitable for personal pictures and documents. Start with the Image Compressor if your goal is a smaller file, or the Image Resizer if you need exact dimensions.'),
 ('pdf-tools', 'PDF Tools', 'Merge, split and read documents.',
  'Handle everyday PDF jobs without installing software: merge several files, extract pages and decode QR codes from images.',
  'Free PDF Tools – Merge and Split PDF Online | ToolNest',
  'Free online PDF tools: merge PDF files, split and extract pages, and read QR codes from images. Everything runs in your browser.',
  'PDF files are opened and edited on your own device using an open-source library, so your documents never leave your computer. Use the PDF Merger to join files and the PDF Splitter to keep only the pages you need.'),
 ('text-tools', 'Text Tools', 'Count, convert, compare and generate.',
  'Simple tools for working with text: count words, change capitalisation, compare two versions and create QR codes.',
  'Free Text Tools – Word Counter, Case Converter, Diff | ToolNest',
  'Free online text tools: word counter, case converter, text diff checker and QR code generator. Fast, private and no sign-up.',
  'These tools help with writing and editing. Check the length of an essay, fix capitalisation, see exactly what changed between two drafts or turn a link into a QR code. Your text stays in your browser.'),
 ('developer-tools', 'Developer Tools', 'Format, encode, generate and convert.',
  'Handy utilities for developers and curious users: format JSON, encode Base64 and URLs, generate UUIDs and passwords, and convert timestamps.',
  'Free Developer Tools – JSON, Base64, UUID, Password | ToolNest',
  'Free online developer tools: JSON formatter, Base64 and URL encoder, UUID v4 generator, timestamp converter and password generator.',
  'Everything here runs client-side, which is important when you handle API data or credentials. Passwords and identifiers are generated with the browser secure random number generator and are never stored.'),
 ('calculators', 'Calculators', 'Age, units, percentages, loans and colors.',
  'Quick calculators and converters for everyday questions: age, units, percentages, loan payments and color codes.',
  'Free Online Calculators & Converters | ToolNest',
  'Free online calculators: age calculator, unit converter, percentage calculator, loan calculator and color converter. Instant results.',
  'Enter your numbers and get an answer immediately. The calculators use standard formulas and exact conversion factors, and nothing you type is saved or sent to a server.'),
]
CAT = {c[0]: dict(slug=c[0], name=c[1], tag=c[2], intro=c[3], title=c[4], desc=c[5], body=c[6]) for c in CATS}

TOOLS = TOOLS_A + TOOLS_B + TOOLS_C + TOOLS_D
BY = {t['slug']: t for t in TOOLS}
assert len(TOOLS) == 22 and len(BY) == 22
for t in TOOLS:
    assert t['cat'] in CAT, t['slug']
    for r in t['related']:
        assert r in BY, (t['slug'], r)

FEATURED = ['image-compressor', 'pdf-merger', 'word-counter', 'qr-code-generator', 'json-formatter', 'password-generator']
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="8" fill="#087653"/>'
        '<path d="M6 17c2 7.5 18 7.5 20 0" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M9.5 15c2 4 11 4 13 0" fill="none" stroke="#65D6A3" stroke-width="2.2" stroke-linecap="round"/>'
        '<circle cx="16" cy="10.5" r="3.4" fill="#65D6A3"/></svg>')

def icon(path):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'

def home(rel): return rel or './'

def card(t, rel, extra=''):
    return (f'<a class="card" href="{rel}tools/{t["slug"]}/"{extra}><span class="ic">{icon(t["icon"])}</span>'
            f'<span><strong>{e(t["name"])}</strong><span class="d">{e(t["short"])}</span></span></a>')

def header(rel, current=''):
    nav = ''.join(f'<a href="{rel}{c}/"{" aria-current=\"page\"" if c == current else ""}>{e(CAT[c]["name"])}</a>' for c in CAT)
    return (f'<a class="skip" href="#main">Skip to content</a><header class="site-head"><div class="wrap">'
            f'<a class="logo" href="{home(rel)}" aria-label="{BRAND} home">{LOGO}<span>{BRAND}</span></a>'
            f'<nav class="nav" aria-label="Main"><a href="{home(rel)}"{" aria-current=\"page\"" if current=="home" else ""}>Home</a>{nav}</nav></div></header>')

def footer(rel):
    cats = ''.join(f'<li><a href="{rel}{c}/">{e(CAT[c]["name"])}</a></li>' for c in CAT)
    pop = ''.join(f'<li><a href="{rel}tools/{s}/">{e(BY[s]["name"])}</a></li>' for s in FEATURED)
    return (f'<footer class="site-foot"><div class="wrap"><div class="foot-grid">'
            f'<div><a class="logo" href="{home(rel)}">{LOGO}<span>{BRAND}</span></a>'
            f'<p style="margin-top:10px;max-width:320px">Free online tools that run in your browser. No account, no uploads of your files.</p></div>'
            f'<div><h2>Categories</h2><ul>{cats}</ul></div><div><h2>Popular tools</h2><ul>{pop}</ul></div>'
            f'<div><h2>{BRAND}</h2><ul><li><a href="{home(rel)}">Home</a></li><li><a href="{rel}about/">About</a></li><li><a href="{rel}privacy/">Privacy</a></li></ul></div>'
            f'</div><p class="copy">© {datetime.date.today().year} {BRAND}. Tools run locally in your browser.</p></div></footer>')

def page(rel, path, title, desc, body, current='', scripts=(), ld=None, noindex=False):
    url = f'{DOMAIN}/{path}'
    ldj = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False).replace("</", "<\\/")}</script>' for x in (ld or []))
    sc = ''.join(f'<script defer src="{rel}{s}"></script>' for s in scripts)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#087653">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{rel}favicon.ico" sizes="48x48">
<link rel="stylesheet" href="{rel}assets/css/style.css">
{ldj}
</head>
<body>
{header(rel, current)}
<main id="main">
{body}
</main>
{footer(rel)}
<script defer src="{rel}assets/js/site.js"></script>
{sc}
</body>
</html>
'''

def crumbs(rel, items):
    lis = ''.join((f'<li><a href="{h}">{e(n)}</a></li>' if h else f'<li aria-current="page">{e(n)}</li>') for n, h in items)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f: f.write(content)

def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

urls = []
# ---------- tool pages
for t in TOOLS:
    rel = '../../'
    c = CAT[t['cat']]
    path = f'tools/{t["slug"]}/'
    steps = ''.join(f'<li>{e(s)}</li>' for s in t['steps'])
    faqs = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faqs'])
    related = ''.join(card(BY[r], rel) for r in t['related'])
    body = f'''<div class="wrap">
{crumbs(rel, [('Home', rel), (c['name'], f'{rel}{c["slug"]}/'), (t['name'], None)])}
<h1>{e(t['name'])}</h1>
<p class="intro">{e(t['intro'])}</p>
<section class="tool" id="tool" aria-label="{e(t['name'])}">
<noscript><p class="status err">JavaScript is required to use this tool. Please enable it in your browser.</p></noscript>
{t['ui']}
</section>
<section><h2>How to use the {e(t['name'])}</h2><ol class="steps">{steps}</ol></section>
<section><h2>Frequently asked questions</h2>{faqs}</section>
<section class="section"><h2>Related tools</h2><div class="grid">{related}</div>
<p style="margin-top:14px">More in <a href="{rel}{c['slug']}/">{e(c['name'])}</a>.</p></section>
</div>'''
    ld = [
     {"@context": "https://schema.org", "@type": "WebApplication", "name": t['name'], "url": f'{DOMAIN}/{path}',
      "description": t['desc'], "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any (web browser)",
      "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
     {"@context": "https://schema.org", "@type": "FAQPage",
      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faqs']]},
     breadcrumb_ld([('Home', f'{DOMAIN}/'), (c['name'], f'{DOMAIN}/{c["slug"]}/'), (t['name'], f'{DOMAIN}/{path}')]),
    ]
    scripts = [f'assets/vendor/{l}' for l in t['libs']] + [f'assets/js/tools/{t["slug"]}.js']
    write(path + 'index.html', page(rel, path, t['title'], t['desc'], body, current=t['cat'], scripts=scripts, ld=ld))
    write(f'assets/js/tools/{t["slug"]}.js', '/* ToolNest – ' + t['name'] + '. Runs entirely in the browser. */\n' + t['js'].strip() + '\n')
    urls.append((path, '0.8'))

# ---------- category pages
for slug, c in CAT.items():
    rel = '../'
    path = f'{slug}/'
    ts = [t for t in TOOLS if t['cat'] == slug]
    others = ''.join(f'<a href="{rel}{o}/">{e(CAT[o]["name"])}<small>{e(CAT[o]["tag"])}</small></a>' for o in CAT if o != slug)
    body = f'''<div class="wrap">
{crumbs(rel, [('Home', rel), (c['name'], None)])}
<h1>{e(c['name'])}</h1>
<p class="intro">{e(c['intro'])}</p>
<div class="section"><div class="grid">{''.join(card(t, rel) for t in ts)}</div></div>
<section><h2>About these tools</h2><p class="intro">{e(c['body'])}</p></section>
<section class="section"><h2>Explore other categories</h2><div class="cats">{others}</div></section>
</div>'''
    ld = [breadcrumb_ld([('Home', f'{DOMAIN}/'), (c['name'], f'{DOMAIN}/{path}')]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": c['name'], "url": f'{DOMAIN}/{path}', "description": c['desc']}]
    write(path + 'index.html', page(rel, path, c['title'], c['desc'], body, current=slug, ld=ld))
    urls.append((path, '0.9'))

# ---------- homepage
rel = ''
chips = '<button type="button" class="chip" data-cat="all" aria-pressed="true">All tools</button>' + ''.join(
    f'<button type="button" class="chip" data-cat="{s}" aria-pressed="false">{e(c["name"])}</button>' for s, c in CAT.items())
allcards = ''.join(card(t, rel, f' data-cat="{t["cat"]}" data-name="{e(t["name"].lower())}" data-kw="{e(t["kw"].lower())} {e(t["short"].lower())}"') for t in TOOLS)
feat = ''.join(card(BY[s], rel) for s in FEATURED)
catcards = ''.join(f'<a href="{s}/">{e(c["name"])}<small>{e(c["tag"])}</small></a>' for s, c in CAT.items())
body = f'''<section class="hero"><div class="wrap">
<h1>Free Online Tools for Everyday Tasks</h1>
<p class="lead">Simple, useful and free tools. No account required. Get things done directly in your browser.</p>
<div class="search"><label for="tool-search" class="sr">Search tools by name</label><input type="search" id="tool-search" placeholder="Search tools, e.g. “compress image” or “JSON”" autocomplete="off"></div>
<div class="chips" role="group" aria-label="Filter tools by category">{chips}</div>
</div></section>
<div class="wrap">
<section class="section"><h2>Featured tools</h2><div class="grid">{feat}</div></section>
<section class="section" aria-labelledby="all-h"><h2 id="all-h">All tools</h2>
<div class="grid" id="all-tools">{allcards}</div>
<p class="empty" id="no-results" hidden>No tools match your search. Try a different word or choose “All tools”.</p></section>
<section class="section"><h2>Browse by category</h2><div class="cats">{catcards}</div></section>
<section class="section"><div class="note"><span aria-hidden="true">🔒</span><p style="margin:0"><strong>Your files stay with you.</strong> Images, PDFs and text are processed in your browser. They are never uploaded to a server, and passwords you generate are never stored. <a href="privacy/">Read our privacy notes</a>.</p></div></section>
</div>'''
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": f'{DOMAIN}/',
       "description": "Free online tools that run in your browser."}]
write('index.html', page(rel, '', 'ToolNest – Free Online Tools for Everyday Tasks',
      'Free online image, PDF, text, developer and calculator tools. No account needed and files stay in your browser.', body, current='home', ld=ld))
urls.insert(0, ('', '1.0'))

# ---------- about / privacy
about = f'''<div class="wrap prose-page">{crumbs('../', [('Home', '../'), ('About', None)])}
<h1>About {BRAND}</h1>
<p class="intro">{BRAND} is a collection of free online tools for everyday tasks. The goal is simple: tools that are useful, fast and respect your privacy.</p>
<h2>How it works</h2>
<p>Every tool runs in your web browser. When you compress an image, merge PDFs or format JSON, the work happens on your own device. Your files are not sent to our servers.</p>
<h2>Third-party code</h2>
<p>PDF tools use the open-source <strong>pdf-lib</strong> library (MIT licence). The QR Code Reader uses <strong>jsQR</strong> (Apache 2.0) and the QR Code Generator uses <strong>qrcode-generator</strong> (MIT). They are hosted on this site itself, not loaded from another server.</p>
<h2>Free to use</h2>
<p>All tools are free and need no account. New tools are added over time.</p></div>'''
write('about/index.html', page('../', 'about/', f'About {BRAND} – Free Browser-Based Tools', f'About {BRAND}: free online tools that run in your browser, without uploading your files.', about))
priv = f'''<div class="wrap prose-page">{crumbs('../', [('Home', '../'), ('Privacy', None)])}
<h1>Privacy</h1>
<p class="intro">Short version: your files and text are processed on your device and are not uploaded to {BRAND}.</p>
<h2>Your files and input</h2>
<p>Images, PDFs, text and other input you give to a tool are processed locally in your browser. We do not receive, store or see them. Passwords generated by the Password Generator are created on your device and are never saved or transmitted.</p>
<h2>Cookies and tracking</h2>
<p>This website does not set cookies and does not include analytics or advertising scripts. If that changes in the future, this page will be updated first and tool inputs will never be sent to analytics services.</p>
<h2>Hosting</h2>
<p>Like any website, the host that serves these pages may keep standard technical server logs, such as IP address and requested page. This does not include the content you enter into a tool.</p>
<h2>Contact</h2>
<p>If you have questions about this Privacy Policy or ToolNest, you can contact us at: <a href="mailto:toolnest.contact@tutamail.com">toolnest.contact@tutamail.com</a></p></div>'''
write('privacy/index.html', page('../', 'privacy/', f'Privacy – {BRAND}', f'How {BRAND} handles your data: files and text stay in your browser and are not uploaded.', priv))
urls += [('about/', '0.3'), ('privacy/', '0.3')]

# ---------- 404 (absolute asset paths so it works at any URL depth)
r404 = '/'
nf = f'''<div class="wrap prose-page" style="padding:60px 20px;text-align:center"><h1>Page not found</h1>
<p class="intro" style="margin:0 auto 24px">The page you are looking for does not exist or may have moved. Try the homepage or one of the categories.</p>
<p><a class="btn" href="/">Go to the homepage</a></p>
<div class="cats" style="margin-top:32px">{''.join(f'<a href="/{c}/">{e(CAT[c]["name"])}<small>{e(CAT[c]["tag"])}</small></a>' for c in CAT)}</div></div>'''
h = page('/', '404.html', f'Page not found – {BRAND}', 'The page could not be found.', nf)
h = h.replace('<link rel="canonical" href="%s/404.html">\n' % DOMAIN, '').replace('<meta property="og:url" content="%s/404.html">\n' % DOMAIN, '')
h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
write('404.html', h)

# ---------- sitemap, robots, favicon, headers
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p, pr in urls:
    sm.append(f'  <url><loc>{DOMAIN}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>')
sm.append('</urlset>')
write('sitemap.xml', '\n'.join(sm) + '\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
write('favicon.svg', LOGO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true" focusable="false"', ''))
write('_headers', '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n\n/assets/*\n  Cache-Control: public, max-age=86400\n')
print(f'Built {len(TOOLS)} tools, {len(CAT)} categories, {len(urls)} sitemap URLs. Domain: {DOMAIN}')
