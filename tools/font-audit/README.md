# Arabic type audit (standing pre-report step, per Ibrahim 2026-11-29)

Single type system for every page of every project: Cairo (headings/brand/prices) +
Almarai (body). No Latin-display fallback for Arabic text, no letter-spacing or
italics on Arabic, body line-height ~1.75, headings ~1.4, Almarai only at 400/700.

Usage (from repo root):
  python3 -m http.server 8901 --bind 127.0.0.1 &
  python3 tools/font-audit/inject.py ar/pay/index.html   # writes __audit__.html next to the page
  google-chrome --headless=new --disable-gpu --no-sandbox --window-size=390,844 \
    --virtual-time-budget=12000 --dump-dom http://127.0.0.1:8901/ar/pay/__audit__.html > out.dom.html
  python3 tools/font-audit/analyze.py                     # run in dir holding *.dom.html
  # delete every __audit__.html before committing

Flags any Arabic-text element whose computed font stack does not start with
Cairo/Almarai, Almarai-only stacks at weights other than 400/700, italics, and
non-zero letter-spacing. Run over every /ar page and every demo/*/ar page;
expected result: 0 off-system elements. Latin-text elements (brand wordmark,
$ prices) in other fonts are fine.

EN pages: run analyze_en.py the same way over every EN Soluté page and
demo/*/index.html. EN system: headings Fraunces, body DM Sans, handwritten
accents Caveat only. Demo lightbox icon buttons (Arial) are whitelisted.
Expected: 0 off-system elements.

Screenshot rule: full-viewport (100svh) heroes must be captured at a real
viewport size (390x844), never inside a tall full-page capture (cover-fit
upscales a slice and looks blurred).
