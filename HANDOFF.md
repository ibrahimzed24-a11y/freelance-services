# HANDOFF — 4 new Solute segments (branch `segments-wip`)

Updated: 2026-11-28 ~23:35 EET by the site task agent. Branch base: main @ 261e056.

## Goal
Build and publish 4 approved new segments (Ibrahim approved 8:11pm, parent confirmed 11:30pm):
beauty salon, dental clinic, cafe, car rental (Gulf angle). EN + AR parity each.
Dental positioning must stay SEPARATE from Valioz Health.

## Done on this branch
- d9a9ec1: photo pools in demo/{salon,dental,cafe,car}/img/*.webp (hero.webp, hero-800.webp,
  + 4 gallery shots per segment). Real Unsplash non-premium photos (premium filtered, AI/render
  keyword filtered), all credited in PHOTO-CREDITS.md. Contact sheets reviewed visually.
- Nothing else yet. No pages built.

## Remaining work, in order
1. Landing pages: copy photographers/index.html -> salon/index.html, dental/index.html,
   cafe/index.html, car-rental/index.html (match existing top-level dir naming; sitemap/segnav
   must agree). Adapt copy per segment. Then ar/<seg>/index.html from ar/photographers/index.html.
   Rules: plain non-technical client copy; offer ONLY "first month 50% off"; free first concept;
   before/one month/after method with real data only; never mention AI; no invented prices/results.
2. Demo sites: demo/{salon,dental,cafe,car}/index.html + ar/index.html, modeled on
   demo/photographer/ (newest). Must support ?embed=1 (hides ribbon) and include the demo ribbon
   ONLY if the still-unanswered ribbon question resolves to yes — CHECK WITH PARENT first; ribbon
   decision is still open as of this writing. No city/country names anywhere in demos ("nearby").
   Stepwise phone mockups, mostly visuals, real photos from the pools above.
3. Home page: add 4 cards to the #fields .grid in index.html AND ar/index.html. Also consider the
   hero .ftabs (currently 3 tabs) — extending it touches the tab JS; test carefully.
4. segnav links (in brand.js or per-page nav — check how coaches/hospitality/photographers are linked).
5. sitemap.xml: add 8 new URLs (4 seg + 4 ar) + demo URLs if other demos are listed there.
6. Extract every <script> from changed pages and `node --check` it (one syntax error blanks the page).
7. Screenshot review on a preview deploy FIRST (Ibrahim approves by screenshots; "انشر" = publish).
   Preview: `npx vercel@latest deploy --yes --scope zid16` (token: vault "Vercel token (gate-31)"),
   browser lease config-b, mobile viewport, check console errors + GTM present (GTM-5NLT6RPM).

## Deploy safety (CRITICAL)
- Prod is pinned at commit 9500452. The batch 60a893d (photographers fixes, hospitality rework,
  coaches timing fix, brand.css additions) is HELD unpublished until Ibrahim answers the 1/2 publish
  question. Any prod deploy while held: `git checkout 9500452 -- photographers ar/photographers
  hospitality ar/hospitality coaches ar/coaches brand.css`, deploy, then `git checkout HEAD -- .`
  (Vercel deploys the working tree, not git HEAD). Note: held pages then keep old titles + direct
  GA4 (no GTM) on prod; flag this to parent when deploying.
- Prod deploy: `export VERCEL_TOKEN=$(cat /home/sandbox/.vault/vercel-token-gate-31-*/password) && npx vercel@latest deploy --prod --yes --scope zid16`
- Push: vault "GitHub PAT (gate-31)" as x-access-token to github.com/ibrahimzed24-a11y/freelance-services.
  Pushes do NOT auto-deploy.
- CSS gotcha: never use `go` as a JS state class (brand.css forces background); use `play`.

## Segment copy anchors (from task queue specs)
- salon: beauty salon — cuts, nails, makeup, spa; booking from a phone.
- dental: dental clinic — checkups, cleaning, whitening; SEPARATE from Valioz Health branding.
- cafe: coffee shop — menu, photos, Google Maps presence.
- car-rental: Gulf angle — desert/coast drives, airport pickup, WhatsApp booking.
- All: EN + AR, saturated colours, rounded/mobile-first/symmetric per design rules.

## Open questions (with parent/main, do NOT resolve unilaterally)
1. 1/2 publish question for 60a893d batch (photographers fixes + hospitality rework).
2. Ribbon on demos: yes/no.
3. Chef-line on hospitality page.
4. Audit-form submission route (WhatsApp-first recommended).

## Photo pipeline (if more photos needed)
Script: /tmp/fetch_seg.py (downloads 2 candidates per subject to /tmp/cand_seg with manifest.json).
/tmp is ephemeral — re-create from this doc's SUBJECTS if gone. Filter r.get('premium') and
BAD regex (3d render/illustration/vector/ai). Convert with ImageMagick `convert` (cwebp absent).
