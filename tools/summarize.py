# Reads a saved Playwright tool output and prints/stores the audit summary.
import json, sys
raw = open(sys.argv[1]).read()
s = raw[raw.index('### Result\n') + 11:]; s = s[:s.index('\n### Ran')]
d = json.loads(json.loads(s))
json.dump(d, open(sys.argv[2], 'w'), indent=1)
for k in ['desktop', 'zoom200', 'w320', 'dark']:
    r = d[k]
    print('=====', k, '| overflowX', r['overflowX'], '| pairs pass', r['contrastPasses'], 'fail', len(r['contrastFails']), '| small', len(r['small']), '| truncated', [x for x in r['truncated'] if not x['title']])
    for c in r['contrastFails']: print('  FAIL', c['ratio'], '/', c['need'], c['el'], c['fg'], c['bg'])
    low = sorted([c for c in r['contrastAll'] if c['pass']], key=lambda c: c['ratio'] - c['need'])[:4]
    print('  tightest passes:', [(c['el'][:34], c['ratio']) for c in low])
r = d['desktop']
for f in ['noName', 'small', 'outlineNone', 'reducedMotion', 'transitionAll', 'hoverUngated', 'skipLink', 'scrollRegions', 'smallText']:
    print(' ', f, ':', r[f])
print('tab stops (first 12):'); [print('   ', x) for x in d['tabStops'][:12]]
print('no-ring stops:', [x for x in d['tabStops'] if 'outline=none' in x or 'outline=auto 1px' in x])
print('errs', d['errs'])
