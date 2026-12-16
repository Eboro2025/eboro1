---
name: eboro-instagram
description: Make Instagram/Facebook content for Eboro (posts, stories, Reels, captions) in the app's current brand style. Use whenever the user asks for an Eboro post, story, reel, video, caption, offer graphic or social-media plan.
---

# Eboro Instagram content

Eboro is a food-delivery app in Italy (Cinisello Balsamo / Milano). Audience is Italian, so
**all on-image text and captions are in Italian**. The owner speaks Egyptian Arabic and is not
technical: talk to them in simple Egyptian Arabic, one step at a time, and send finished
images/videos straight into the chat so they can long-press and save them on the phone.

## Brand (the NEW app look — never use the old logo)

- Logo: `instagram/src/logo_new.png` (black wordmark, red O ring, "You Dream. We Deliver.").
  `logo_mark.png` = wordmark only. `*_white.png` versions for dark backgrounds.
  The old navy logo with the red map pin (`images/icons/logo.png`) is outdated: do not use it.
- Colors: yellow gradient `#FBE9A0 → #F2C44E`, ink `#141414`, red `#E2231A`, light grey cards
  `#F4F4F6`, muted text `#7A7A80`. Student offer uses orange `#EF7D2C` on `#FDF0E6`.
- Fonts (Google Fonts): Nunito 800/900 for everything; Montserrat 900 only for big kinetic words.
- Style: rounded cards (radius ~36–44px), black pill buttons, white cards with soft shadow.
- Slogan: "Tu sogni, noi consegniamo."
- 3D art cut from the app: `scooter.png`, `plate.png`, `pizza.png`, `burger.png`, `kebab.png`,
  `drink.png`. App screens with the owner's address hidden: `app_screen_clean.png`,
  `app_home_clean.png`. Never publish a screenshot that still shows a real street address.

## Facts you may use (seen in the app)

- Delivery ("Consegna – A casa tua") and order-at-table ("Al tavolo – Ordina dal locale").
- Login with phone, Apple or Google; guest mode.
- Categories: Cibo, Animali, Convenienza, Alcolici (more may exist; ask before naming others).
- Food types: Pizza, Hamburger, Kebab, Bevande.
- Student account: partner venues apply the discount automatically.
- Code INSTA3 = 3€ off the first order (the Instagram code, replaced BENVENUTO in Dec 2026).
- Delivery in Milano until 7 in the morning (night delivery is a key selling point). Drinks are available.
- App link for bios/stickers: https://eboro.it/app
- Profile: name "Eboro | Consegna Milano" (the name field is searchable). Current bio (written by the owner): "🛵 Delivery a Milano fino alle 7 del mattino / 🍕 Pizza, burger, kebab e drink / 🎁 -3€ sul primo ordine: INSTA3 / 👇 Ordina ora sull'app". It ends with the CTA right above the link; keep the bio under 150 UTF-16 characters (emoji count as 2).
- Known numbers (Dec 2026, from the owner): 127 profile visits, 9 link taps. Priority: Reels 3–4×/week, keyword captions, explicit link CTA.
- Do not invent prices, restaurants, delivery times or payment methods.

## Files

- `instagram/src/designs.html` — every post (1080×1350), story (1080×1920) and the profile
  picture (`#avatar`, 1080×1080) as `<section id=...>`. Add new designs here, reusing its CSS.
- `instagram/src/reel*.html` — Reels driven by `window.setTime(t)`:
  `reel.html` motion 15s, `reel_type.html` kinetic typography 20s, `reel_3d.html` 3D fly-through 30s.
- `instagram/posts/` — exported JPGs/MP4s (JPEG quality 90; export PNG then convert with PIL).
- `instagram/kit.html` — the owner's page (published artifact "Eboro Instagram Kit") with every
  image, the Italian caption, day to post and Arabic explanation. Keep it in sync.
- `instagram/tools/render.js` — renders sections to PNG and reels to frames (usage at its top).

## Workflow

1. Design in HTML with the brand above; render with `instagram/tools/render.js`.
2. Look at a contact sheet of the renders before sending; fix overlaps and text touching edges.
3. Export to `instagram/posts/`, add the item to `kit.html` with its caption, republish the kit.
4. Send the files to the owner and give the caption in a copyable code block.
5. Captions: short Italian lines, a few emoji, "📲 Link in bio", hashtags
   `#eboro #consegnaadomicilio #fooddelivery` + topic tags + `#cinisellobalsamo #milano #milanofood`.
6. Reels are exported silent: tell the owner to add music from Instagram's own library.
7. Commit and push to the working branch.

## Posting

Claude cannot log in to Instagram. Posting for the owner needs a connector (e.g. Metricool linked
to the Instagram Business account) or the Claude in Chrome extension on a computer where the owner
is logged in. Without those, guide the owner to post by hand: save image → Instagram ＋ → POST →
paste caption → Share. Never ask for the Instagram password.
