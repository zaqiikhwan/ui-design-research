# Interaction regression test. Builds a Playwright snippet that drives every control
# and records the observable result. Run through the Playwright MCP "run code" tool.
import json, sys
html = open("dashboard/index.html").read()
out = sys.argv[1]
shots = "/projects/sandbox/.kiro/artifacts/screenshots"
js = f"""async (page) => {{
  const ctx = page.context();
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write'], {{ origin: 'https://demo.local' }}).catch(() => {{}});
  page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.route('https://demo.local/**', r => r.fulfill({{ contentType: 'text/html', body: {json.dumps(html)} }}));
  await page.route('https://rsms.me/**', r => r.abort());
  await page.setViewportSize({{ width: 1280, height: 900 }});
  await page.emulateMedia({{ colorScheme: 'light', reducedMotion: 'no-preference' }});
  await page.goto('https://demo.local/index.html');
  await page.evaluate(() => localStorage.clear()); await page.reload();
  const R = {{}}; const txt = (s) => page.textContent(s);
  const check = (name, ok, got) => {{ R[name] = (ok ? 'PASS' : 'FAIL') + ' · ' + got; }};

  // skip link
  await page.keyboard.press('Tab');
  check('skip link is first stop', (await page.evaluate(() => document.activeElement.textContent)) === 'Skip to content', 'first Tab');
  await page.keyboard.press('Enter');
  check('skip link moves focus to main', await page.evaluate(() => document.activeElement.id === 'main'), await page.evaluate(() => document.activeElement.tagName + '#' + document.activeElement.id));

  // dropdown by keyboard + aria-activedescendant
  await page.focus('#dd-range button'); await page.keyboard.press('ArrowDown');
  const ad1 = await page.getAttribute('#dd-range ul', 'aria-activedescendant');
  await page.keyboard.press('ArrowDown'); await page.keyboard.press('ArrowDown');
  const ad2 = await page.getAttribute('#dd-range ul', 'aria-activedescendant');
  await page.keyboard.press('Enter');
  check('range dropdown keyboard', (await txt('#stats .stat-value')) === '44' && ad1 !== ad2, `activedescendant ${{ad1}} → ${{ad2}}, value ${{await txt('#stats .stat-value')}}`);
  check('focus returns to trigger', await page.evaluate(() => document.activeElement.closest('#dd-range') !== null), 'after Enter');
  check('plural strings', (await txt('#wl-total')) === '24 open items', await txt('#wl-total'));

  // Escape closes menu
  await page.click('#dd-sprint button'); await page.keyboard.press('Escape');
  check('Escape closes dropdown', await page.isHidden('#dd-sprint ul'), 'menu hidden');

  // project dropdown animates via clip-path
  await page.click('#dd-project button'); await page.click('#dd-project li[data-id="Website"]'); await page.waitForTimeout(400);
  check('project dropdown updates chart', (await page.getAttribute('#chart', 'aria-label')).includes('Tomás 88%'), await page.getAttribute('#chart', 'aria-label'));

  // activity filter empty state? (no empty one in default data) -> mentions count
  await page.click('#act-filter [data-f="mention"]');
  check('mentions filter', (await page.$$eval('#activity > li', l => l.length)) === 2, (await page.$$eval('#activity > li', l => l.length)) + ' rows');
  await page.click('#act-filter [data-f="all"]');

  // row menu: mute with undo
  await page.click('#activity .row-menu button'); await page.click('#activity .row-menu li[data-id="mute"]');
  const mutedShown = await page.isVisible('#activity .muted-tag');
  const undoVisible = await page.isVisible('#toast .toast-action');
  await page.waitForTimeout(3500);
  const toastStays = await page.evaluate(() => document.getElementById('toast').classList.contains('show'));
  await page.click('#toast .toast-action');
  check('mute + Undo (toast stays until acted on)', mutedShown && undoVisible && toastStays && !(await page.isVisible('#activity .muted-tag')), `muted=${{mutedShown}} undo=${{undoVisible}} stayed3.5s=${{toastStays}}`);

  // open item dialog from row menu, focus trap + restore
  await page.click('#activity .row-menu button'); await page.click('#activity .row-menu li[data-id="open"]');
  const dlgOpen = await page.isVisible('#sheet');
  const title = await txt('#sheet-title');
  await page.keyboard.press('Escape');
  check('item dialog opens and Escape closes', dlgOpen && !(await page.isVisible('#sheet')) , title);
  check('focus restored after dialog', await page.evaluate(() => !!document.activeElement.closest('.row-menu')), await page.evaluate(() => document.activeElement.getAttribute('aria-label')));

  // mark as done with undo
  await page.goto('https://demo.local/index.html#item-HLM-391');
  await page.waitForSelector('#sheet[open]');
  await page.click('#sheet [data-act="done"]');
  await page.click('#tabs [data-tab="assigned"]');
  const doneRow = await page.$$eval('#list .row', rs => rs.find(r => r.textContent.includes('HLM-391'))?.querySelector('.pill').textContent);
  check('deep link opens item; Mark as done', doneRow === 'Done', 'HLM-391 status ' + doneRow);
  check('tab moves focus to heading + title', (await page.evaluate(() => document.activeElement.textContent)) === 'Assigned to you' && (await page.title()).startsWith('Assigned'), await page.title());

  // status filter empty + Clear filter
  await page.click('#dd-status button'); await page.click('#dd-status li[data-id="At risk"]');
  const emptyMsg = await txt('#list .empty strong');
  await page.click('#list [data-clear]');
  check('filtered empty state + Clear filter', emptyMsg === 'No at risk items' && (await txt('#list-count')).startsWith((await page.$$eval('#list .row', r => r.length)) + ' of'), emptyMsg + ' → ' + await txt('#list-count'));
  await page.click('#tabs [data-tab="summary"]');

  // search with activedescendant -> person dialog
  await page.click('.search input'); await page.keyboard.type('aiko');
  await page.keyboard.press('ArrowDown');
  const sad = await page.getAttribute('.search input', 'aria-activedescendant');
  await page.keyboard.press('Enter');
  check('search → person dialog', sad === 'sr-0' && (await txt('#sheet-title')) === 'Aiko', `activedescendant=${{sad}} title=${{await txt('#sheet-title')}}`);
  await page.keyboard.press('Escape');
  await page.fill('.search input', 'zzz');
  check('search no-results copy', (await txt('#search-results .empty strong')).includes('zzz'), await txt('#search-results .empty strong'));
  await page.fill('.search input', '');

  // export downloads a CSV
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#export')]);
  const st = await dl.createReadStream(); const chunks = []; for await (const c of st) chunks.push(c); const csv = chunks.map(c => c.toString()).join('');
  check('Export downloads CSV', dl.suggestedFilename() === 'helium-work-items.csv' && csv.split('\\n').length === 17, dl.suggestedFilename() + ' · ' + csv.split('\\n').length + ' lines · ' + csv.split('\\n')[1]);

  // new item + Open action
  await page.click('#new-item');
  await page.click('#toast .toast-action');
  check('New work item → Open', (await txt('#sheet-title')).startsWith('HLM-393'), await txt('#sheet-title'));
  await page.keyboard.press('Escape');

  // recap dismiss + undo
  await page.click('#recap-dismiss'); const hidden = await page.isHidden('.recap');
  await page.click('#toast .toast-action');
  const shownAgain = await page.isVisible('.recap');
  check('Not now + Undo', hidden && shownAgain, `hidden=${{hidden}} restored=${{shownAgain}}`);

  // demo links are honest
  await page.click('.nav a:has-text("Home")');
  check('demo link toast', (await txt('#toast-msg')) === 'Home isn’t part of this demo', await txt('#toast-msg'));

  // theme toggle persists
  await page.click('#theme-toggle');
  const theme = await page.evaluate(() => document.documentElement.dataset.theme);
  await page.reload(); const theme2 = await page.evaluate(() => document.documentElement.dataset.theme);
  check('theme toggle + persists', theme === 'dark' && theme2 === 'dark', theme + ' → after reload ' + theme2);
  await page.screenshot({{ path: '{shots}/dashboard-dark.png', fullPage: true }});
  await page.click('#dd-project button'); await page.screenshot({{ path: '{shots}/dashboard-dark-dropdown.png' }});
  await page.keyboard.press('Escape');
  await page.evaluate(() => localStorage.removeItem('theme'));

  // reduced motion: toast and bars must not move
  await page.emulateMedia({{ colorScheme: 'light', reducedMotion: 'reduce' }});
  await page.reload();
  const rm = await page.evaluate(() => {{ const t = getComputedStyle(document.getElementById('toast')); const b = getComputedStyle(document.querySelector('.col > i'));
    return {{ toast: t.transitionProperty, bar: b.transitionProperty }}; }});
  check('reduced motion: only opacity moves', rm.toast === 'opacity' && rm.bar === 'all' || rm.bar === 'none', JSON.stringify(rm));

  // forced colors: cards and inputs keep an edge
  await page.emulateMedia({{ forcedColors: 'active', reducedMotion: 'reduce' }});
  await page.reload(); await page.waitForTimeout(200);
  await page.screenshot({{ path: '{shots}/dashboard-forced-colors.png' }});
  const fc = await page.evaluate(() => getComputedStyle(document.querySelector('.card')).borderTopStyle);
  check('forced colors keeps card edge', fc === 'solid', 'border-top-style ' + fc);

  R.errors = errs.length ? errs.join(' | ') : 'none';
  await page.close();
  return JSON.stringify(R, null, 1);
}}"""
open(out, "w").write(js)
