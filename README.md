# ToolNest

Free online tools that run entirely in the visitor's browser. Plain HTML, CSS and JavaScript: **no build step, no backend, no database, no account**.

## What is inside

| Section | Pages |
|---|---|
| Homepage | `/` (search + category filters) |
| Categories | `/image-tools/`, `/pdf-tools/`, `/text-tools/`, `/developer-tools/`, `/calculators/` |
| 22 tools | `/tools/<tool-name>/` (one folder and one `index.html` each) |
| Other | `/about/`, `/privacy/`, `404.html`, `robots.txt`, `sitemap.xml`, `favicon.svg`, `favicon.ico` |

The 22 tools: Image Compressor, Image Resizer, Image Format Converter, Image to PDF, PDF Merger, PDF Splitter, QR Code Reader, Word Counter, Case Converter, Text Diff Checker, QR Code Generator, JSON Formatter, Base64 Encoder/Decoder, URL Encoder/Decoder, UUID Generator, Timestamp Converter, Password Generator, Age Calculator, Unit Converter, Percentage Calculator, Loan Calculator, Color Picker and Converter.

```
toolnest/
├── index.html                 homepage
├── image-tools/ pdf-tools/ text-tools/ developer-tools/ calculators/   category pages
├── tools/<name>/index.html    22 tool pages
├── about/  privacy/
├── 404.html  robots.txt  sitemap.xml  favicon.svg  favicon.ico  _headers
├── assets/
│   ├── css/style.css          all styling
│   ├── js/site.js             shared helpers + homepage search/filter
│   ├── js/tools/<name>.js     one script per tool
│   └── vendor/                third-party libraries (hosted here, no CDN)
└── dev/                       optional page generator (see below)
```

## Test it on your computer

Use a tiny local web server (a plain double-click on `index.html` will show the homepage, but links to folders like `tools/word-counter/` only work properly through a server).

1. Install Python 3 if you do not have it (python.org).
2. Open a terminal **inside the `toolnest` folder**.
3. Run: `python3 -m http.server 8000` (on Windows: `py -m http.server 8000`).
4. Open <http://localhost:8000> in your browser.

Alternative: in VS Code, install the "Live Server" extension, right-click `index.html` and choose "Open with Live Server".

## Deploy to Cloudflare Pages (through GitHub)

1. Create a GitHub repository and upload **the contents of the `toolnest` folder** (so `index.html` is at the top level of the repo).
2. In Cloudflare: **Workers & Pages → Create → Pages → Connect to Git**, then choose your repository.
3. Build settings: **Framework preset: None**, **Build command:** *(leave empty)*, **Build output directory:** `/` (the project root).
4. Press **Save and Deploy**. Every `git push` redeploys the site.

Folder URLs such as `/tools/json-formatter/` work directly and survive a page refresh, and `404.html` is served automatically for unknown URLs.

## Set your real domain (important for SEO)

The canonical URLs, Open Graph URLs, `sitemap.xml` and `robots.txt` currently use the placeholder **`https://YOUR-DOMAIN.com`**. When you have your domain, run this once from the project root:

```
python3 dev/build.py --domain https://your-real-domain.com
```

(or search-and-replace `https://YOUR-DOMAIN.com` in all files). Then submit `https://your-real-domain.com/sitemap.xml` in Google Search Console.

## Adding or changing a tool

The pages are generated from `dev/tools_a.py` … `dev/tools_d.py` (page text, HTML interface and JavaScript of each tool). Edit the text there, run `python3 dev/build.py`, and the pages, tool scripts and sitemap are regenerated. To add a tool, add one entry to those lists, then add a link from a related tool if you wish. You can also simply edit the generated HTML/JS files directly; the `dev` folder is optional and can be deleted.

## Libraries (all self-hosted in `assets/vendor/`)

| Library | Used by | Licence |
|---|---|---|
| pdf-lib 1.17.1 | PDF Merger, PDF Splitter, Image to PDF | MIT |
| jsQR 1.4.0 | QR Code Reader | Apache 2.0 |
| qrcode-generator 1.4.4 | QR Code Generator | MIT |

No CDN requests, no analytics, no cookies. Uploaded files never leave the browser.

## Privacy and security notes

- Files and text are processed locally. Nothing is uploaded.
- Passwords use `crypto.getRandomValues()` with rejection sampling (no modulo bias) and are never stored.
- User text is inserted into pages with `textContent`, never `innerHTML`.
- `_headers` adds basic security headers on Cloudflare Pages.

## Testing status (what was and was not verified)

**Automatically tested** (simulated browser, jsdom): all 22 tool pages load without JavaScript errors; calculation logic of Word Counter, Case Converter, Text Diff Checker, JSON Formatter, Base64, URL encoder, UUID (v4 format over 200 samples), Timestamp, Password, Age, Unit, Percentage, Loan, Color; QR generate → decode round trip; PDF merge and split end to end with real PDF files; homepage search and category filters. A script also checked that all 30 pages have exactly one H1, no broken internal links, no `target="_blank"`, and that the sitemap lists all 30 URLs.

**Not tested in a real browser** (no real browser was available): the visual layout on mobile and desktop, the Image Compressor / Resizer / Format Converter / Image to PDF / QR Code Reader with real photos, clipboard copy and file downloads. These use standard browser APIs (canvas, File, Blob, clipboard), but please try each once after deploying, and report anything odd.

Some browsers (older Safari) cannot create WebP files; the tools show a clear message when that happens.
<!-- Trigger Cloudflare Pages deployment -->
