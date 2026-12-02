# Kuanysh Kozhanbayev | Personal portfolio
Software Engineering TSIS #01, KBTU. Static, dependency-free website.

## Run
Open `index.html` directly or run `python -m http.server 8000` from this directory and visit http://localhost:8000.

## Structure
- `index.html`: semantic layout and English fallback
- `styles.css`: responsive dark theme
- `translations.js`: localized content
- `app.js`: language controller
- `docs/`: design sources and implementation record

## Deployment
Upload only index.html, styles.css, translations.js and app.js into the InfinityFree subdomain's htdocs directory. Enable HTTPS and retest. No database, login, analytics or contact form. Email links require an email client. Public email may attract spam.

## Ownership
Student-supplied profile content; AI-assisted original implementation. No external images, fonts, libraries or copied templates. System fonts and CSS only. No third-party component licenses required. Student must review translations and coursework claims before publishing. No license grant for student content is assumed.

## v0.2 enhancement
Student feedback: all three languages worked in local v0.1 review; year counter should read 3 instead of 03; layout felt empty. Added profile terminal, statistics, education timeline, original inline hobby illustrations, subject and project badges, active navigation and a keyboard-accessible achievement dialog (five logo clicks or footer button). No external images or dependencies. Browser verification of v0.2 remains pending.

## Quality revision v0.4
The design remains unchanged. See docs/quality-review.md and docs/quality-results.json for the accessibility corrections and scoped test evidence. Independent-person and hosted-site tests are still pending.

### v0.5 review candidate
T7 review fixes active Contact navigation at the bottom of the page and adds regression checks at 320px in all three languages. See `docs/agentic-review.md` and `docs/quality-results.json`. Local student retest and deployment evidence remain pending.
