import json, re, glob, html as ihtml
OK = {'Fraunces','DM Sans','Caveat'}
total = 0
for f in sorted(glob.glob('*.dom.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<pre id="FONTAUDIT">(.*?)</pre>', s, re.S)
    if not m: continue
    data = json.loads(ihtml.unescape(m.group(1)))
    flags = []
    for key, r in data.items():
        fam, wt, style, ls, size = key.split(' | ')
        first = fam.split(',')[0].strip().strip("'\"")
        if r['lat'] == 0: continue
        if first == 'Arial' and all(x in ('button.x','button.pv','button.nx') for x in r['sels']): continue  # icon glyphs
        if first not in OK:
            flags.append((r['lat'], key, list(r['sels'])[:6], r['samples'][:2]))
    if flags:
        total += sum(x[0] for x in flags)
        print(f"== {f.replace('.dom.html','')}: {sum(x[0] for x in flags)} off-system Latin els")
        for n, key, sels, samples in flags:
            print(f"   [{n}] {key} | {sels} | {samples}")
print(f"\nTOTAL off-system Latin-text elements: {total}")
