# Builds a Playwright snippet that loads dashboard/index.html and runs tools/audit.js
# at several viewports. Output is written to tools/audit-result.json by the caller.
import json, sys
html = open(sys.argv[2] if len(sys.argv) > 2 else "dashboard/index.html").read()
audit = open("tools/audit.js").read()
out = sys.argv[1]
js = f"""async (page) => {{
  page = await page.context().newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  const res = {{}};
  for (const [name, w, h, scheme] of [['desktop',1280,900,'light'],['zoom200',640,450,'light'],['w320',320,700,'light'],['dark',1280,900,'dark']]) {{
    await page.emulateMedia({{ colorScheme: scheme }});
    await page.setViewportSize({{ width: w, height: h }});
    await page.setContent({json.dumps(html)});
    await page.waitForTimeout(900);
    res[name] = await page.evaluate({json.dumps(audit)});
  }}
  // keyboard walk: tab through the first 40 stops and record the focus ring
  await page.emulateMedia({{ colorScheme: 'light' }});
  await page.setViewportSize({{ width: 1280, height: 900 }});
  await page.setContent({json.dumps(html)});
  const stops = [];
  for (let i = 0; i < 40; i++) {{
    await page.keyboard.press('Tab');
    stops.push(await page.evaluate(() => {{ const e = document.activeElement; const cs = getComputedStyle(e);
      return (e.getAttribute('aria-label') || e.textContent || e.placeholder || e.tagName).trim().slice(0,28) + ' | outline=' + cs.outlineStyle + ' ' + cs.outlineWidth + ' | shadow=' + (cs.boxShadow !== 'none'); }}));
  }}
  res.tabStops = stops;
  res.errs = errs;
  await page.close();
  return JSON.stringify(res);
}}"""
open(out, "w").write(js)
