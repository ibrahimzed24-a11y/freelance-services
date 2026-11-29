# HANDOFF — 4 new Solute segments (branch `segments-wip`)

Updated: 2026-11-28 ~23:35 EET by the site task agent. Branch base: main @ 261e056.

## Goal
Build and publish 4 approved new segments (Ibrahim approved 8:11pm, parent confirmed 11:30pm):
beauty salon, dental clinic, cafe, car rental (Gulf angle). EN + AR parity each.
Dental positioning must stay SEPARATE from Valioz Health.

## Done on this branch (all committed + pushed to origin/segments-wip)
- d9a9ec1 photo pools demo/{salon,dental,cafe,car}/img (real Unsplash non-premium, credited).
- c619603 root thumbs salon/dental/cafe/car.webp (+2 variants) + extra race tiles.
- 3f344d1 4 landing pages EN: salon/, dental/, cafe/, car-rental/ (from photographers template,
  full per-segment copy, ld+json, dat JSON, segnav with all 7 segments, audit chips).
- f2a6530 4 landing pages AR in ar/<seg>/ (full Arabic copy).
- a0376f5 4 demo sites EN: demo/{salon,dental,cafe,car}/ (gallery+lightbox+filter tabs, packages,
  steps, faq, booking form, sample ribbon kept, ?embed=1 hides ribbon).
- 2669276 + 28aea14 4 demo sites AR + preload path fix.
- faf9bbf home "Pick your field" cards EN+AR (7 cards now).
- b23711f sitemap entries (16 urls, hreflang pairs, valid XML).
- All scripts node --check'ed; all referenced images exist; no city/country names in demos.
- NOTE on demos: built to match the existing demos, which INCLUDES the .sample ribbon.
  The ribbon question is still unanswered; if Ibrahim says no ribbon, remove the .sample div
  from demo/*/index.html + demo/*/ar/index.html (the ?embed=1 hook already hides it in embeds).

## Remaining work, in order
1. Screenshot review on a preview deploy (Ibrahim approves by screenshots; "انشر" = publish).
   Preview deploy of this branch was started 23:46 EET (log /tmp/preview-deploy.log, may be gone).
   If needed re-run: `npx vercel@latest deploy --yes --scope zid16` (NOT --prod).
   Browser lease config-b. Check each new page EN+AR: hero, demos render, race runs, chat demo,
   images load, no console errors, GTM-5NLT6RPM present, home cards show, mobile layout (390px
   iframe trick or narrow viewport).
2. Send screenshots to parent with the publish question for the 4 segments.
3. Prod deploy ONLY after Ibrahim's "انشر": merge/rebase segments-wip onto main (main has moved:
   0202927 Bing meta tag — rebase or merge main into segments-wip first), then deploy --prod,
   then push main. Prod deploy process in Deploy safety below.
4. Site-wide segnav: the 4 new pages link all 7 segments, but the OLD pages (home, hospitality,
   photographers, coaches + AR) still show only 3. Optional follow-up: add the 4 new links to the
   segnav on all old pages EN+AR. Decide with parent whether to include in the same publish.
5. Hero .ftabs on home still has only 3 tabs (Hospitality/Photographers/Coaches). Extending it
   touches the tab JS; not done. Optional follow-up.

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

## 2026-11-28 23:52 EET - preview review done
- BUG FIXED (1b9809d): landing generators dropped the `<style>` open tag when replacing the ld+json line (original line ended `</script><style>`); all 8 new landing pages (EN+AR) rendered raw CSS as text. Fixed by restoring `</script><style>`. Lesson: any line-based head edit must preserve trailing tags; always screenshot one generated page per generator run.
- New preview: https://freelance-services-m5iok3tci-zid16.vercel.app (built from 1b9809d). All 18 new routes + home EN/AR + sitemap verified 200 with correct titles. AR demo URLs are /demo/<seg>/ar/ (NOT /ar/demo/).
- Visual review passed: salon EN+AR landings, demo salon EN+AR (sample ribbon present), home EN+AR, mobile 390px salon (nav wraps to two rows cleanly). GTM present, 0 broken above-fold images.
- NOTE: AR pages redirect to EN if visitor lang pref is EN (standard site lang script, same as old pages; use ?lang=ar to force). Home top nav + hero ftabs still show only the 3 old segments (flagged to parent, awaiting decision). New segments reachable from home via the 7-card section.
- NEXT: awaiting Ibrahim's screenshot review + "انشر" for segments publish. On approval: merge main (0202927) into segments-wip, deploy --prod, push main, verify live, update sitemap if needed.

## 2026-11-29 02:00 EET - segment redesigns (branch redesign-segments)
- Ibrahim rejected the 4 Soluté segment pages (salon/dental/cafe/car-rental) as photographers-template clones (skeleton similarity 94.9-97%). Rebuilt each as a distinct design, EN first, on branch redesign-segments (off main 54dfdc7).
- Designs: salon = blush/rose service-menu (menu-card hero, build-an-enquiry demo, speed demo); dental = mint/teal calm-clinic (appointment-card hero, treatments grid, slot-picker demo); cafe = espresso/cream menu-board (dark board hero, photo marquee, tabbed menu demo); car-rental = dark slate+amber fleet (filterable fleet cards, steps, trust band). Each keeps old page's head (GTM, lang script, meta, JSON-LD), GTM noscript, audit form + dat JSON + audit script (auto-currency line removed), brand.js.
- Latest preview: https://freelance-services-ew5u1y9qu-zid16.vercel.app (commits through d39f59c). Demos click-tested live (salon enquiry totals, cafe tabs, car fleet filter); all inline scripts node --check'd; hero-adjacent images load eagerly (lazy blanks screenshots).
- Old pages saved pre-edit: /tmp/old-{salon,dental,cafe,car}.html. New sources: /tmp/new-{salon,dental,cafe,car}-{style.css,body.html}.
- Review set (9 screenshots desktop+390px per segment) sent to parent 2026-11-29 ~02:01 EET for Ibrahim's approval.
- NEXT: on design approval, build AR versions of the 4 pages (parity), fresh EN+AR screenshot set, publish ONLY on Ibrahim's "انشر" (merge to main, vercel deploy --prod, push main). Prod still serves old pages.
- Agent expires ~19:20 EET 2026-11-29; if AR is not done, a follow-up agent should pick up from this note.

## 2026-11-29 02:10 EET - AR versions built, awaiting انشر
- Designs approved by Ibrahim 02:02 EET. Car-rental fleet photos fixed first (d1daac0): sedan=white sedan by sea, SUV=Jeep Wrangler beach, van=white passenger van at airport drop-off; new files demo/car/img/fleet-{sedan,suv,van}.webp (old demo files kept, demo uses them with honest captions). Photo CDN ids: sedan photo-1623869675781-80aa31012a5a, van photo-1787028331201-75a0abb8ab0e (unsplash.com, non-premium); SUV from earlier pool (Luke Bender, /photos/djYhHrz0x1s). Unsplash napi now 401s from sandbox; photos fetched via cloud browser page src extraction.
- AR versions of all 4 pages (404230e): ar/<seg>/index.html = old AR head (Arabic meta/ld+json, dir=rtl) + new CSS with RTL patches (font paths ../../, text-align flips, faq margin flip, salon wapprev radius flip, cafe marquee padding-left+direction:ltr) + translated Arabic body + old AR audit section/dat/audit-script (geo auto-currency line removed, same as EN). Car filter uses data-c attributes; cafe menu keys are Arabic tab labels.
- All inline scripts node --check'd. AR demos click-tested live (salon enquiry $85 Arabic preview, cafe tabs, car filter). 16-shot EN+AR review set sent to parent ~02:10 EET.
- Latest preview: https://freelance-services-22ip4eqan-zid16.vercel.app (force AR with ?lang=ar; the lang script redirects to EN for EN-pref visitors otherwise).
- NEXT: publish ONLY on Ibrahim's انشر: merge redesign-segments into main, vercel deploy --prod, push main, verify live EN+AR, update sitemap if the old one lists old pages. Old live pages stay until then.

## 2026-11-29 02:15 EET - Arabic typography fix + smart lead form /start
- Ibrahim: "all the Arabic fonts are ugly"; his rule: professional Arabic font pairing everywhere, mobile-first (design 390px first), check mobile renders first.
- Fix (41e67ed): all AR pages now use Cairo (headings, variable 200-1000) + Almarai (body, 400/700), self-hosted woff2 in /fonts/ (cairo-var-{ar,lat}.woff2, almarai-{400,700}-{ar,lat}.woff2) with exact Google unicode-range subsets. Removed Fraunces/DM Sans/Caveat faces from AR styles; appended overrides: html{letter-spacing:0}, body{line-height:1.75}, h1-h4{letter-spacing:0!important;line-height:1.4}, *{font-style:normal!important}. STANDING RULE: Arabic copy = Cairo headings + Almarai body, self-hosted, no Latin display fallback, no letter-spacing/italic on Arabic.
- New smart lead form /start/ + /ar/start/ (same commits + bc0ab06): 3 free-value radio cards (free demo website / free SEO+AI-answers plan / free social content plan), name (optional), website or social link (optional, validated), email + WhatsApp (required, validated). On submit: wa.me/201203455111?text=<summary> via window.open (visitor sends from own WhatsApp), background POST to freelance-crm-zid.vercel.app/api/intake (segment:'start'), background POST to web3forms (access_key 51bcd0dc-... email fallback). Success panel shows the summary bubble + a WhatsApp send button. Free-benefits section + FAQ with FAQPage JSON-LD schema; honest copy (explicit "no one can promise Google rankings"). Ibrahim's steering applied: SEO/GEO-minded answer-style wording, free benefits stated clearly.
- Tested live on preview: empty submit shows field errors; valid submit shows success panel with correct summary and wa.me URL (verified href). AR start tested same shape. Mobile 390px verified first, then desktop; all screenshots sent to parent.
- Server-side WhatsApp delivery (sending TO Ibrahim without visitor pressing send) would need Meta WhatsApp Business Cloud API: app + phone number ID + permanent token + a small endpoint holding the token. Free tier exists but needs Meta business setup; wa.me route works today at zero setup.
- Latest preview: https://freelance-services-almxl99jx-zid16.vercel.app
- NEXT: nothing on prod. Publish still gated on Ibrahim's انشر for the segment redesign set; /start publish needs his OK too (new page).

## 2026-11-29 02:17 EET - bidi fix + VERCEL DEPLOY LIMIT HIT
- Fixed AR mixed-direction glitches (aeb6d73, pushed): cafe board line "دفعة طازجة الساعة الثامنة والثانية" (words), cafe hours + dental slot times in Arabic-Indic digits (٧:٠٠–٢٣:٠٠, ٦:٣٠ مساء). Rule: clock times in Arabic runs = Arabic-Indic digits or words; $ prices and counts (5 مقاعد, 50%) stay Latin digits.
- VERCEL LIMIT: account hit free-tier cap "more than 100 deployments/day, try again in 24 hours" at ~02:15 EET 2026-11-29. The bidi fix is committed+pushed but NOT on any preview/prod. Preview https://freelance-services-almxl99jx-zid16.vercel.app still serves pre-fix cafe/dental text. Prod publish (on انشر) will also fail until the limit resets (~02:15 EET 2026-11-30). Follow-up agent: retry `npx vercel deploy --yes --scope zid16` after reset, verify the fix live, tell parent the fresh preview URL.
- Verified the fix via local renders (google-chrome headless on python http.server serving /tmp/freelance-services; fonts are self-hosted so render is faithful) - mobile 390px first, then desktop + full-page cafe. Screenshots sent to parent.

## 2026-11-29 02:25 EET - duplicate-nav fix + /start centering (local only, NOT deployed)
- Ibrahim flagged (screenshots): (1) mobile header showed segment links twice on homepage (header nav + hero tabs); (2) /start "What you get free" cards + FAQ left-aligned while headings centered.
- Homepage EN+AR (index.html, ar/index.html): header nav no longer lists the 7 segments (hero .ftabs already does) - now "Sample sites"(#samples) + "Say hello"(#wh) / "موقع تجريبي" + "قل مرحبا". Mobile grid 3->2 cols.
- brand.css @media(max-width:700px): .hd nav is now one single-row horizontal scroll (flex:1 1 100%, nowrap, overflow-x:auto, safe center, hidden scrollbar). Affects homepage, photographers, coaches, hospitality, pay EN+AR. NOTE: brand.css loads AFTER inline <style> on those pages, so its !important rules win - inline mobile .hd blocks there are inert leftovers.
- 4 redesigned segments + /start (EN+AR, no brand.css): inline @media added - logo row + single scroll nav row on mobile.
- /start EN+AR centering: .freeb cards, .faq summary (flex, marker inline after text, no float), .faq details p all text-align:center. Form labels/inputs and the WhatsApp success bubble stay left/start-aligned on purpose (functional controls; bubble mimics a chat message).
- hospitality mobile header intentionally shows only logo + last link ("Free mini-audit") - pre-existing design, left as is.
- Verified via local renders 390px first (+1280 desktop spot check): home EN+AR, salon EN+AR, cafe AR, photographers EN+AR, coaches EN, /start EN+AR full page, pay EN. Screenshots sent to parent.
- STILL not deployed anywhere (Vercel daily limit until ~02:15 EET Nov 30). Live previews still serve pre-fix pages.

## 2026-11-29 02:31 EET - FAQ marker + ar/start font bug + AR wording sweep (378e029, pushed, NOT deployed)
- Ibrahim flagged the AR FAQ ("do you think this is OK?") and "the font looks terrible at the bottom of the page" on /ar/start.
- FAQ marker (start EN+AR): summary is display:block;text-align:center;padding:16px 20px;line-height:1.55; ::after content "\00A0+" / "\00A0–" inline (no float/flex, marker truly symmetrical with centered text).
- ar/start FAQ font bug root cause: .faq summary font-family listed "IBM Plex Sans Arabic", which is NOT loaded on that page → system Arabic fallback (the ugly font he saw). Now Cairo,Almarai,system-ui. Rest of ar/start already Almarai body lh1.75 / Cairo headings.
- NEW BUG FOUND + FIXED: brand.js appends a sticky #cta anchor to every page that loads it, but /start pages (EN+AR) load brand.js WITHOUT brand.css → rendered as a raw blue underlined link at page bottom (visible in Ibrahim's screenshot too). Added #cta pill styles inline to both /start pages (terracotta --g-cta, hidden until scroll). Pre-existing at HEAD, not from the redesign.
- Wording sweep across ALL /ar pages (fixes): ar/start (هل تضمنون المركز الأول في جوجل؟ / بمن يضمن ذلك / هل أحتاج إلى موقع موجود أصلًا؟ / سبع أفكار لمنشورات ×2 / يُفتح ملخصك), start EN ("Do you guarantee first place on Google?" ×2, no ranking promises in answer), ar/index (كل الأنشطة هنا خيالية، وللعرض فقط / باقة محتوى للتواصل الاجتماعي / نسجل كيف تظهر اليوم), ar/salon (أنشئ استفسارا / ما تفعله الزائرة / أترك ملفاتك الأصلية كما هي ×3), ar/photographers (أترك ملفاتك الأصلية ×3, ويجعل الناس يجدونك ×3, لينز آند لايت ×2), ar/dental (تصل رسالتك إلى العيادة على واتساب فتؤكدها.), ar/cafe (هكذا يتنقل الزائر / خلطة البيت، شوفان أو كامل الدسم ×2), ar/car-rental (الحجز يستغرق دقيقة), ar/coaches class times → Arabic-Indic (٠٧:٠٠, ١٨:٣٠ in markup + JS data; demo only).
- GOTCHA: ar/photographers + ar/coaches entity-encode Arabic in markup (&#1604;...) - plain grep misses Arabic text there; search entity forms.
- Verified locally 390px: ar/start full page (hero, free cards, form, FAQ, footer), start EN FAQ+footer, ar/coaches times card. All executable inline scripts node --check'd. JSON-LD re-validated. Coaches/photographers sections render FADED in static full-page captures - that is the .bv reveal-on-scroll animation (brand.css) not firing below the fold in a screenshot, NOT a defect.
- OPEN QUESTION for Ibrahim (relayed via parent): ar/index, ar/photographers, ar/coaches, ar/hospitality, ar/pay still use IBM Plex Sans Arabic (self-hosted a4/a7 woff2, loads fine, looks OK) while his standing rule is Cairo headings + Almarai body. Migrate those approved pages too, or leave since approved?
- STILL not deployed anywhere. Vercel daily limit resets ~02:15 EET Nov 30. On انشر: merge redesign-segments → main, vercel deploy --prod, verify live.

## 2026-11-29 02:37 EET - IBM Plex -> Cairo+Almarai migration, all remaining AR pages (pushed, NOT deployed)
- Ibrahim answered the open question: migrate. Done on ar/index, ar/photographers, ar/coaches, ar/hospitality, ar/pay. Group A segments (ar/salon, ar/dental, ar/cafe, ar/car-rental) + ar/start were already Cairo/Almarai; their only Plex refs are unused @font-face fallback declarations (never downloaded).
- Method per page: (1) swapped Plex-first stacks inline (body -> Almarai,Cairo,system-ui,sans-serif; headings/.hand/.brand -> Cairo,Almarai,system-ui,sans-serif; hospitality's blanket [lang=ar] * !important rule -> Almarai); (2) appended a <style> block right before </head> (AFTER the brand.css link, so it wins ties): 6 shared faces from /fonts/ (cairo-var-{ar,lat}.woff2, almarai-{400,700}-{ar,lat}.woff2), [lang=ar] body lh 1.75, h1-h4 Cairo !important lh 1.4 letter-spacing 0, .card b/.price/.big/.tg/.brand Cairo, .hand/.hi/.kick Cairo !important (brand.css sets those to DM Sans !important -> was silently rendering system Arabic for Arabic kickers), .mqi span Almarai, *{font-style:normal!important}; (3) removed a4/a7 preload links (ar/index, ar/hospitality, ar/photographers, ar/coaches).
- ar/pay was [dir=rtl]-styled: body stack swapped to Almarai first; [dir=rtl] h1 inherit now picks up the appended Cairo !important rule.
- SCREENSHOT TRICK: these brand.js pages hide below-fold sections (.bv opacity:0 until IntersectionObserver) so static full-page captures show blank/faded middles. --force-prefers-reduced-motion disables that (brand.js returns early; brand.css shows .bv) -> faithful full-page render. --blink-settings=scriptEnabled=false produces NO screenshot in this chrome build, do not use. Old-vs-new hospitality compared this way: identical structure, +714px height from lh 1.75 (expected).
- Verified 390px (reviewed myself): ar/index hero/mid/tail, ar/photographers hero/mid/tail (multi-step form, pricing card), ar/coaches hero/mid/tail (form, pricing), ar/hospitality full page in 4 chunks (menu demo, tabs, bullets, FAQ, form, footer), ar/pay full page. Desktop 1280 spot: ar/index + ar/hospitality. No system-fallback patches, no bidi breakage, no overflow. All executable inline scripts node --check clean.
- STILL not deployed anywhere (Vercel limit until ~02:15 EET Nov 30). On انشر: merge redesign-segments -> main, vercel deploy --prod, verify live.

## 2026-11-29 02:48 EET - Single type system enforced everywhere + ar/pay RTL polish (pushed, NOT deployed)
- STANDING RULES (Ibrahim, this morning): (1) Cairo headings + Almarai body is the single type system for EVERY page of EVERY project; the computed-style font audit is a PERMANENT pre-report step. (2) Execute his words literally; never guess or add anything without telling him first; label inferences as proposals and wait for his OK.
- Audit harness committed at tools/font-audit/ (inject.py + analyze.py + README with usage). Run it over all /ar pages AND demo/*/ar pages before any report with visuals; expected: 0 off-system elements.
- Results: /ar pages 146 -> 0 off-system Arabic-text elements; demo/*/ar pages 718 -> 0. Total 864 -> 0. Method: headless Chrome getComputedStyle over every text-bearing element at 390px.
- brand.css gained [lang=ar]-scoped fixes (EN untouched): zero letter-spacing on .brand/.card b/.price/.big/.tg; .ftab and .stamp -> Cairo; .mqi span -> Almarai 700 (was IBM Plex).
- Segment pages (salon/dental/cafe/car-rental): nav links, chips buttons, form labels, .out, days/trust/menu-name spans 600 -> 700 (Almarai only ships 400/700); .eyebrow tracking .14em -> 0; cafe board small .2em -> 0. Cairo h1/h2 weights (600) untouched = approved look.
- Demo pages (demo/*/ar): single tail override rule now Almarai body + Cairo headings (!important), 6 self-hosted faces injected, a4/a7 preloads dropped, h1-h3 lh 1.3 -> 1.4, hero h1 1.25 -> 1.4, body lh 1.75. IBM Plex @font-face left as unused fallback (never downloaded).
- ar/pay fixes (Ibrahim flagged via screenshot): (a) chevron arrows were DOUBLE-mirrored - old code had a manual scaleX(-1) flip on top of Unicode auto-mirroring, so arrows pointed the wrong way; removed the flip, arrows now render as trailing left-pointing chevrons (correct RTL-forward); back link entity swapped to &lsaquo; so it renders "Soluté ›" pointing right (RTL back). (b) Option cards restructured: name + price on one baseline top row, desc full-width below (was: price floating vertically-centered at left against 2-3 lines of text). (c) Spacing calmed: card gap 14->18px, padding 20/22px, desc 14px lh 1.75. (d) All Caveat/Fraunces/DM Sans classes serving Arabic text (.hi, .offer-title, .next .kicker, figcaption, .option .name, .price) -> Cairo/Almarai; h1 Cairo 800 lh 1.4. Muted #6f6155 on #FFFDF8 = 5.7:1 (AA pass).
- EN pay checked at 390px: no glyph/font issues. NOTE: EN cards keep the old floating-price layout; AR now uses the top-row layout. Aligning EN = PROPOSAL awaiting Ibrahim's OK (literal-execution rule).
- His ar/pay screenshot showed a STALE deployed build (pre font-migration); the mixed faces he saw are already gone locally. Nothing deployed; Vercel limit resets ~02:15 EET Nov 30; publish still gated on his انشر.

## 2026-11-29 02:53 EET - EN type unification (pushed, NOT deployed)
- EN system (per parent, Ibrahim's $$ rule): headings Fraunces (800 on brand.css pages, 500-700 as designed on segment pages), body DM Sans (400/500/700), accents real Caveat (700; cafe/salon/coaches/photographers/hospitality kickers + notes), prices Fraunces/Caveat per page design. Demo sites keep their own look (fake client brands) - all already Fraunces+DM Sans+Caveat.
- brand.css had STALE ALIASES: @font-face "Fraunces" and "Caveat" both pointed at nunito-800.woff2. Now point at the real files (fraunces-normal/italic, caveat-normal - all in /fonts/). Same alias bug fixed on coaches/photographers/hospitality/pay (Caveat -> dmsans-normal) -> caveat-normal.
- brand.css headings (line 27 + .tg/.mqi/.stamp/step badges) Nunito -> Fraunces: homepage/coaches/photographers/hospitality/pay h1s flip serif. VISIBLE CHANGE on approved pages - flagged to Ibrahim, veto at screenshot review.
- Audit counts: EN off-system Latin els 94 (Nunito stacks) -> 0. Arial only on demo lightbox × ‹ › buttons (intentional, whitelisted in tools/font-audit/analyze_en.py... the AR analyze.py IS committed).
- EN pay defect (parent-reported thin faces): fixed via real Caveat 700 + Fraunces h1. EN/AR pay layout parity proposal still HELD (parent asking Ibrahim).
- demo/cafe/ar "blurry sushi hero" = SCREENSHOT ARTIFACT: my 2400px-tall capture window made the 100svh hero cover-fit upscale a slice of the (vetted, sharp) hero.webp. True 390x844 render is sharp. No asset change needed. Lesson: screenshot full-viewport heroes at real viewport size (390x844), not in tall full-page captures.

## 2026-11-29 ~03:00 EET — nav pill + EN hero + hospitality reduced-motion (HEAD 41fe1e9)
- .ftabs (homepage EN+AR only): bg now solid #fff (was rgba .75 -> seam over hero blob), overflow-x:auto + hidden scrollbar, padding 6px, 26px mask fade at overflow edge scoped to <=600px, dir-aware (ltr fades right, rtl left).
- .hd nav (segment pages + start, 14 files EN+AR): same 26px fade cue scoped to <=640px (was scrollable with no cue).
- EN-only hero fixes in brand.css (html[lang="en"]): h1 mark gradient stop 50% (Fraunces line box; AR stays 62% for Cairo); mobile .stamp is an anchored sticker (absolute, inset-inline-end:16px, bottom:-20px, 92px, rotate(-6deg)) + .fbody padding-bottom:88px. PROPOSAL PENDING: same sticker for AR homepage stamp.
- hospitality/index.html + ar/hospitality/index.html: reduced-motion + <=880px path made .device lose translateX(-50%) centering (rendered clipped right, covering caption). New media block (max-width:880px and reduced-motion): .right flex column, .device static, .cap static. Normal scroll-driven hero untouched.
- Screenshots/audit artifacts: /tmp/shots6/ (v2/v3 = fixed states). EN audit (18 pages): 0 off-system.
- Screenshots MUST be served over local HTTP (python3 -m http.server): all asset links are absolute (/brand.css, /brand/logo...). file:// renders unstyled. Heroes using 100svh/sticky (.stage) must be shot at true 390x844, never tall windows.
- Copy freeze 2:57: no copy rewrites until the copywriting research playbook lands (Ibrahim called demo cafe AR hero copy cheesy).
- Pending Ibrahim: Fraunces keep/revert (1/2); EN pay layout parity; AR stamp sticker.

## Round 3:00 (parent defects)
- demo/restaurant: <=480px header (brand nowrap 19px, smaller Reserve) so "Ember & Olive" stays one line.
- brand.css: AR hero mark band stop 48% (Cairo line box).
- ar/hospitality kicker: "Soluté" on its own line; .hand made inline-block (br was dead inside flex).
- Inline-Latin inventory on other AR pages (GA4, SEO/GEO, PDF, Rose & Comb, Soluté) NOT changed: awaiting Ibrahim's call.
- Audits: AR 0, EN 0 off-system.
- demo/restaurant: extra <=300px header rule (device mock iframe is 256px wide) so Reserve clears frame edge.

## No-inline-Latin in Arabic (Ibrahim 2026-11-29, option 1)
- All AR pages (ar/*, demo/*/ar): Latin terms written in Arabic. Soluté in sentences/titles/meta/links -> سولوتيه; GA4 -> تحليلات جوجل; SEO -> تحسين محركات البحث; SEO+GEO -> تحسين محركات البحث وإجابات الذكاء الاصطناعي; PDF -> بي دي إف; Rose & Comb -> روز آند كومب; ChatGPT -> تشات جي بي تي; English image aria-labels -> Arabic captions.
- Latin kept only standalone: logo wordmark, JSON-LD brand name, and `<span dir="ltr">Soluté</span>` on its own line (ar/hospitality kicker, ar/pay PayPal name line, which must match the real PayPal merchant name).
- Lint: python3 tools/font-audit/lint_inline_latin.py (exit 1 on any hit). Run with the font audits before every report.

## Nav centering + hospitality hero (Nov 29 ~3:17)
- brand.js: on load, fonts.ready and debounced resize, the active tab in `.hd nav` / `nav.seg` is scrolled to the centre of its strip. Verified at 390x844 on 12 segment pages (EN+AR).
- hospitality (EN+AR): `.stage` padding-top 64px -> 92px at <=880px so the kicker pill is not hidden under the header. AR kicker is now one line, "أهلا بك في سولوتيه." (no inline Latin).

## Email logo v2 (Nov 29)
- solute-email-logo.png at the repo root (618x185, v2 lockup) replaces the retired black/coral file. The repo is static from the root and has no public/ dir, so the URL is https://freelance-services-zid16.vercel.app/solute-email-logo.png after the next approved deploy.

## Email logo final naming (Nov 29)
- solute-email-logo-teal.png (root, 824x247 v4 teal/terra lockup, transparent) is the new file. After the next approved deploy: https://freelance-services-zid16.vercel.app/solute-email-logo-teal.png
- solute-email-logo.png (old name) is restored to the retired version, unchanged from main, so nothing already pointing at it moves.

## Nav edge fades + start privacy line (Nov 29 ~3:58)
- brand.js/brand.css: tab strips (`.hd nav`, `nav.seg`, `.ftabs`) fade BOTH edges at <=640px, only on the side that still has hidden tabs (--fl/--fr set from scroll position, RTL-aware). cafe, car-rental, dental, salon (EN+AR) do not load brand.css, so they carry the same rule inline.
- /start and /ar/start: one sentence under the submit button saying name, email and WhatsApp go to Ibrahim by WhatsApp and email and are saved in his own contact list. Code truth: the form sends (1) a WhatsApp message to +201203455111, (2) an email via web3forms, (3) a POST to freelance-crm-zid.vercel.app/api/intake (his CRM), plus page-view/lead tracking events to the same app and GA4/GTM.
- The "first month 50% off" claim is grounded in Ibrahim's own messages of Nov 28 (7:41pm "اول شهر بيبقي ٥٠٪ خصم", 8:01pm voice note referring to "the 50% we discussed"); kept as is.
