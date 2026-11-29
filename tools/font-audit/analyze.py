import json, re, glob, html as ihtml
OK = {'Cairo','Almarai'}
total_flag_els = 0
for f in sorted(glob.glob('*.dom.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<pre id="FONTAUDIT">(.*?)</pre>', s, re.S)
    page = f.replace('.dom.html','')
    if not m:
        print(f"== {page}: NO AUDIT DATA"); continue
    data = json.loads(ihtml.unescape(m.group(1)))
    flags = []
    for key, r in data.items():
        fam, wt, style, ls, size = key.split(' | ')
        first = fam.split(',')[0].strip().strip("'\"")
        has_ar = r['ar'] > 0
        stack_ok = any(f in fam for f in OK)
        problems = []
        if has_ar and first not in OK:
            problems.append('family=' + first)
        if has_ar and 'Almarai' in fam and 'Cairo' not in fam and wt not in ('400','700'):
            problems.append('weight=' + wt + ' (Almarai has only 400/700)')
        if has_ar and style != 'normal':
            problems.append('style=' + style)
        if has_ar and ls not in ('normal','0px'):
            problems.append('letter-spacing=' + ls)
        if problems:
            sels = sorted(r['sels'].items(), key=lambda x:-x[1])[:6]
            flags.append((r['ar'], key, problems, sels, r['samples']))
    flags.sort(key=lambda x:-x[0])
    print(f"== {page}: {sum(x[0] for x in flags)} Arabic-text elements off-system across {len(flags)} style buckets")
    total_flag_els += sum(x[0] for x in flags)
    for ar, key, problems, sels, samples in flags:
        print(f"   [{ar} els] {key}")
        print(f"      problems: {'; '.join(problems)}")
        print(f"      selectors: {', '.join(f'{a} x{n}' for a,n in sels)}")
        print(f"      samples: {samples}")
print(f"\nTOTAL off-system Arabic-text elements: {total_flag_els}")
