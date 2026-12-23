# sergiogimenez.com
Personal website / blog based on Hugo

## CV and PDF

Edit `content/cv/index.md` for the headline, location and sections. The front
matter includes examples of the Markdown and job shortcode syntax. The header
uses the name, email and social links in `config/_default/languages.en.toml`.

**Generate PDF** on `/cv/` prints the current page with the CV styles in
`assets/css/custom.css`. The Academic and Europass downloads are separate files.

To check an edit locally, run `python3 scripts/cv-pdf.py`. Add an output
path to save a copy, e.g. `python3 scripts/cv-pdf.py ~/Downloads/CV-preview.pdf`.
The script builds Hugo in a temporary directory and checks A4 size, text
and link destinations. It flags a third page for review and keeps all content
in the exported PDF. Review the page breaks after substantial edits.

The optional check uses Python 3.11+, Playwright and PyMuPDF
(`python3 -m pip install playwright pymupdf`). It uses system Chromium when
available, or a browser installed with `python3 -m playwright install chromium`.

## Agent-readiness

The site exposes machine-readable interfaces for AI agents/crawlers:

- `/llms.txt` and `/llms-full.txt` ([llmstxt.org](https://llmstxt.org) standard)
- Markdown version of every page: append `index.md` to its URL, or send `Accept: text/markdown` (content negotiation via Cloudflare Transform Rule)
- Full-text RSS (`/index.xml`), JSON-LD `Person`/`Article` schema, AI-crawler-friendly `robots.txt` with Content Signals
- `Link` HTTP header on the homepage pointing to `llms.txt`/`llms-full.txt`/sitemap (Cloudflare Transform Rule)

Note: content negotiation and the `Link` header are Cloudflare Transform Rules
(zone `sergiogimenez.com`, dashboard → Rules → Transform Rules), not in this repo.

Audit: `scripts/agent-readiness.sh [base_url]` (default `http://localhost:1313`) — exits non-zero if any check fails.
