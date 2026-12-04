# Adding an app

Each app gets its own page in both languages and an entry in the privacy policy's **App-specific details** section. Do it one app at a time.

Pick a **slug** first: lowercase letters, digits and hyphens, e.g. `word-quest`. Below, `APP-SLUG` means your slug.

## 1. Create the app pages

```sh
mkdir -p apps/APP-SLUG en/apps/APP-SLUG
cp apps/_template/tr.html apps/APP-SLUG/index.html
cp apps/_template/en.html en/apps/APP-SLUG/index.html
```

In both new files:

- replace `__APP_NAME__`, `__APP_SLUG__`, `__APP_TAGLINE__` (one sentence) and `__APP_STORE_URL__` (the `https://apps.apple.com/...` link),
- fill in the facts list (account, data processed, services, ads, retention) and the in-app account deletion path, or remove the "Account deletion" section if the app has no accounts,
- delete the `<meta name="robots" content="noindex">` line and the `TEMPLATE` / `ŞABLON` comment at the top of `<main>`.

## 2. List the app

Add a card inside the `APP-CARDS` comment markers (a ready-made card is in the comment) and remove the "Yakında" / "Coming soon" card on:

- `index.html` and `apps/index.html` (link `/apps/APP-SLUG/`)
- `en/index.html` and `en/apps/index.html` (link `/en/apps/APP-SLUG/`)

## 3. Add the app-specific privacy details

In `privacy/index.html` **and** `en/privacy/index.html`, section 14 ("Uygulamaya özel ayrıntılar" / "App-specific details"):

- copy the `<section id="app-APP-SLUG">` template from the `APP-SPECIFIC` comment and paste it above `<!-- APP-SPECIFIC:END -->`,
- fill it in with the same facts as the app page,
- remove the "Henüz listelenmiş bir Uygulama yok." / "No Apps are listed yet." line,
- update the "Son güncelleme" / "Last updated" date at the top.

The app pages link to `/privacy/#app-APP-SLUG`, so the `id` must match the slug.

## 4. If the app does something new

If the app uses a service or data type not yet described in the general texts (for example Firebase Analytics, Sign in with Apple, location, a new server provider), also update:

- the general sections of `privacy/index.html` and `en/privacy/index.html` (data, recipients, transfers, retention),
- `kvkk/index.html` (data categories, recipients, explicit consent list),
- the App Store privacy label in App Store Connect, so it matches.

Legal changes should be reviewed by a lawyer.

## 5. Check and commit

```sh
python3 tools/check_site.py
```

In App Store Connect use: Marketing URL `https://eyupkhrmn.github.io/` (or the app page), Support URL `https://eyupkhrmn.github.io/apps/APP-SLUG/` or `/support/`, Privacy Policy URL `https://eyupkhrmn.github.io/privacy/`.
