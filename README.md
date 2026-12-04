# eyupkhrmn.github.io

> **Legal texts should be reviewed by a lawyer.** The privacy policy, KVKK notice, terms of use and account deletion pages are general templates written for the developer's apps. They are not legal advice and must be checked by a qualified lawyer (GDPR / UK GDPR / KVKK / Turkish consumer law) before you rely on them.

## What this is

The static website of an independent mobile app developer, published with GitHub Pages from the `main` branch (repository root). It is the **Marketing URL** for all of the developer's App Store apps and hosts the GDPR (EU/UK) and KVKK (Turkey) compliant legal pages that cover every app.

- Plain HTML + one CSS file. No JavaScript, no cookies, no analytics, no external fonts or scripts.
- Turkish is the default language; English lives under `/en/`. Every page has a TR/EN switcher.
- Light and dark mode follow the operating system (`prefers-color-scheme`).
- `.nojekyll` turns off Jekyll, so every file (including `app-ads.txt`) is served exactly as committed and nothing is processed by Liquid.

## Pages

| Page | Turkish | English |
| --- | --- | --- |
| Home | `/` | `/en/` |
| Apps list | `/apps/` | `/en/apps/` |
| Privacy Policy | `/privacy/` | `/en/privacy/` |
| KVKK Aydınlatma Metni | `/kvkk/` | (Turkish only; EN switcher goes to `/en/privacy/`) |
| Terms of Use | `/terms/` | `/en/terms/` |
| Support | `/support/` | `/en/support/` |
| Account Deletion | `/account-deletion/` | `/en/account-deletion/` |
| Not found | `/404.html` (bilingual) | |
| AdMob app-ads.txt | `/app-ads.txt` (unchanged) | |

Other files: `assets/style.css`, `assets/favicon.svg`, `robots.txt`, `apps/_template/` (app page templates, `noindex`), `apps/README.md` (how to add an app), `tools/check_site.py` (offline checker).

Suggested App Store Connect URLs: Marketing URL `https://eyupkhrmn.github.io/`, Support URL `https://eyupkhrmn.github.io/support/` (or the app's own page), Privacy Policy URL `https://eyupkhrmn.github.io/privacy/` (or `/en/privacy/`).

## Controller details

The data controller and contact shown on every page are **Eyüp Kahraman** and **eyupkhrmn61@icloud.com** (a `mailto:` link). No postal address is published. To change them later, search and replace these two strings across the `.html` files, e.g.:

```sh
grep -rl --include='*.html' 'eyupkhrmn61@icloud.com' . | xargs sed -i '' 's/eyupkhrmn61@icloud.com/new@example.com/g'
```

If a postal address is ever needed (for example for written KVKK applications), add an "Adres" / "Address" row next to the email in section 1 of `privacy/index.html`, `en/privacy/index.html` and `kvkk/index.html`, and a postal application option in section 10 of `kvkk/index.html`.

## How to add an app

See [`apps/README.md`](apps/README.md). In short: copy the two templates in `apps/_template/` to `apps/<slug>/index.html` and `en/apps/<slug>/index.html`, add a card to the home and apps pages, and add the app's entry to the **App-specific details** section of both privacy policies.

## Checking the site

```sh
python3 tools/check_site.py
```

Checks offline that every page is well-formed and that every internal link and `#anchor` resolves. To preview locally, serve the folder with any static server (links are root-relative, so opening files directly with `file://` will not load the CSS), e.g. `python3 -m http.server 8000 --bind 127.0.0.1`.
