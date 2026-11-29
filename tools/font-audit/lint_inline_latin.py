#!/usr/bin/env python3
"""Static lint: Latin words inside Arabic text (Ibrahim's no-inline-mix rule, 2026-11-29).
Run from repo root:  python3 tools/font-audit/lint_inline_latin.py
Scans ar/**/index.html and demo/*/ar/index.html: visible text nodes, <title>, and meta
content/alt/aria-label attributes, and string literals in scripts/JSON data blocks.
Pass file paths as arguments to lint rendered DOM dumps instead. A text node that has Arabic letters AND a Latin word
(2+ letters) is flagged. Allowed: a Latin brand on its own span dir="ltr" (own line),
and text nodes with no Arabic at all (standalone wordmark). Exit 1 if anything is flagged."""
import re, glob, html, sys
AR = re.compile(r'[\u0600-\u06FF]'); LAT = re.compile(r'[A-Za-z]{2,}')
files = sys.argv[1:] or sorted(glob.glob('ar/**/index.html', recursive=True) + ['ar/index.html'] + glob.glob('demo/*/ar/index.html'))
bad = 0
for f in dict.fromkeys(files):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    scripts = re.findall(r'<script\b[^>]*>(.*?)</script>', s, flags=re.S|re.I)
    s = re.sub(r'<(script|style|noscript)\b.*?</\1>', '', s, flags=re.S|re.I)
    s = re.sub(r'<span[^>]*dir="ltr"[^>]*>.*?</span>', '', s, flags=re.S)
    items = [t for t in re.findall(r'>([^<>]+)<', s)]
    items += re.findall(r'<meta[^>]+(?:content)="([^"]*)"', s)
    items += re.findall(r'\b(?:alt|aria-label|title)="([^"]*)"', s)
    for sc in scripts:  # string literals inside scripts / JSON data blocks (rendered into the page)
        items += [re.sub(r'<[^>]*>', ' ', m[1:-1].replace('\\"','"')) for m in re.findall(r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"", sc)]
    for t in items:
        t = html.unescape(t).strip()
        if AR.search(t) and LAT.search(t):
            bad += 1; print(f'{f}: {t[:100]}')
print(f'TOTAL inline-Latin-in-Arabic: {bad}')
sys.exit(1 if bad else 0)
