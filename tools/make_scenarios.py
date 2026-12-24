# Screenshots each ?__data= scenario at 390 and 1280px. Serves the local file through
# page.route so location.search works (setContent has no URL).
import json, sys
html = open("dashboard/index.html").read()
out = sys.argv[1]
shots = "/projects/sandbox/.kiro/artifacts/screenshots"
js = f"""async (page) => {{
  page = await page.context().newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  const HTML = {json.dumps(html)};
  await page.route('https://demo.local/**', r => r.fulfill({{ contentType: 'text/html', body: HTML }}));
  await page.route('https://rsms.me/**', r => r.abort());
  const res = {{}};
  for (const sc of ['long', 'de', 'huge', 'empty']) {{
    for (const w of [390, 1280]) {{
      await page.setViewportSize({{ width: w, height: 900 }});
      await page.goto('https://demo.local/index.html?__data=' + sc);
      await page.waitForTimeout(350);
      await page.screenshot({{ path: '{shots}/sc-' + sc + '-' + w + '.png', fullPage: true }});
      res[sc + w] = await page.evaluate(() => {{
        const bad = [];
        document.querySelectorAll('body *').forEach(n => {{
          const r = n.getBoundingClientRect(); if (!r.width || n.closest('[hidden]') || n.closest('dialog:not([open])')) return;
          const cs = getComputedStyle(n);
          if (n.scrollWidth > n.clientWidth + 1 && cs.overflowX === 'visible' && n.children.length === 0 && n.textContent.trim())
            bad.push('overflows: ' + n.tagName + '.' + n.className + ' “' + n.textContent.trim().slice(0, 40) + '” ' + n.scrollWidth + '>' + n.clientWidth);
          if (r.right > innerWidth + 1 && cs.position !== 'fixed') bad.push('past viewport: ' + n.tagName + '.' + n.className + ' right=' + Math.round(r.right));
        }});
        return {{ scrollW: document.documentElement.scrollWidth, bad: [...new Set(bad)].slice(0, 12) }};
      }});
    }}
  }}
  res.errs = errs;
  await page.close();
  return JSON.stringify(res);
}}"""
open(out, "w").write(js)
