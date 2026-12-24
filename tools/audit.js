// In-page audit used for AUDIT.md. Run with page.evaluate(auditSource).
// Measures rendered contrast pairs (WCAG 2), accessible names, hit areas,
// focus indicators and a few layout checks. Pure DOM, no dependencies.
(() => {
  const cv = document.createElement("canvas"); cv.width = cv.height = 1;
  const cx = cv.getContext("2d", { willReadFrequently: true });
  const rgba = (c) => {
    cx.clearRect(0, 0, 1, 1); cx.fillStyle = "#000"; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = cx.getImageData(0, 0, 1, 1).data; return [r, g, b, a / 255];
  };
  const over = (top, bot) => { const a = top[3]; return [0, 1, 2].map((i) => top[i] * a + bot[i] * (1 - a)).concat(1); };
  const lum = ([r, g, b]) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  // Background = everything painted under the element's centre, composited bottom-up.
  // elementsFromPoint catches siblings (e.g. a bar behind a label), not just ancestors.
  const ownBg = (n) => rgba(getComputedStyle(n).backgroundColor);
  const bgOf = (el) => {
    el.scrollIntoView({ block: "center", inline: "nearest" });
    // Sample at the centre of the element's own text, not its box.
    const tn = [...el.childNodes].find((n) => n.nodeType === 3 && n.textContent.trim());
    let r = el.getBoundingClientRect();
    if (tn) { const rg = document.createRange(); rg.selectNodeContents(tn); const tr = rg.getBoundingClientRect(); if (tr.width) r = tr; }
    const x = Math.min(Math.max(r.left + r.width / 2, 0), innerWidth - 1);
    const y = Math.min(Math.max(r.top + r.height / 2, 0), innerHeight - 1);
    let stack = document.elementsFromPoint(x, y);
    const i = stack.indexOf(el);
    stack = i >= 0 ? stack.slice(i) : [el, ...stack];
    let hasImage = false; const layers = [];
    for (const n of stack) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage !== "none" && n !== document.body && n !== document.documentElement) hasImage = true;
      const c = ownBg(n); if (c[3] > 0) { layers.push(c); if (c[3] === 1) break; }
    }
    let base = [255, 255, 255, 1];
    for (let k = layers.length - 1; k >= 0; k--) base = over(layers[k], base);
    return { bg: base, hasImage };
  };
  const label = (el) => {
    const t = (el.getAttribute("aria-label") || el.textContent || "").trim().replace(/\s+/g, " ");
    const id = el.id ? "#" + el.id : ""; const cls = el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/).join(".") : "";
    return `${el.tagName.toLowerCase()}${id}${cls} “${t.slice(0, 40)}”`;
  };
  const visible = (el) => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && !el.closest("[hidden]"); };

  // 1. Text contrast: every element with its own direct text node.
  const contrast = [];
  const seen = new Set();
  document.querySelectorAll("body *").forEach((el) => {
    if (!visible(el) || ["SCRIPT", "STYLE", "svg", "use", "symbol"].includes(el.tagName)) return;
    const own = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (!own) return;
    const cs = getComputedStyle(el);
    const fg = rgba(cs.color); const { bg, hasImage } = bgOf(el);
    const fgc = over([fg[0], fg[1], fg[2], fg[3] * +cs.opacity], bg);
    const r = ratio(fgc, bg);
    const size = parseFloat(cs.fontSize), weight = +cs.fontWeight;
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    const need = large ? 3 : 4.5;
    const key = cs.color + "|" + bg.join(",") + "|" + need;
    if (seen.has(key)) return; seen.add(key);
    contrast.push({ el: label(el), fg: cs.color, bg: `rgb(${bg.slice(0, 3).map(Math.round).join(" ")})`, size, ratio: +r.toFixed(2), need, pass: r >= need, overImage: hasImage });
  });

  // 2. Interactive elements: name, size, focus ring.
  const interactive = [...document.querySelectorAll("a[href], button, input, select, textarea, [tabindex]:not([tabindex='-1'])")].filter(visible);
  const noName = [], small = [], noFocus = [];
  interactive.forEach((el) => {
    const name = (el.getAttribute("aria-label") || el.textContent || el.getAttribute("placeholder") || el.getAttribute("title") || "").trim();
    const labelled = el.labels && el.labels.length && el.labels[0].textContent.trim();
    if (!name && !labelled) noName.push(label(el));
    const r = el.getBoundingClientRect();
    if (r.width < 24 || r.height < 24) small.push(`${label(el)} ${Math.round(r.width)}×${Math.round(r.height)}`);
  });
  // focus ring check: does any :focus-visible rule exist and do sheets remove outlines?
  const rules = [...document.styleSheets].flatMap((s) => { try { return [...s.cssRules]; } catch { return []; } }).flatMap((r) => r.cssRules ? [...r.cssRules, r] : [r]);
  const focusRules = rules.filter((r) => r.selectorText && r.selectorText.includes(":focus")).map((r) => r.selectorText);
  const outlineNone = rules.filter((r) => r.style && (r.style.outline === "none" || r.style.outlineStyle === "none" || r.style.outline === "0px")).map((r) => r.selectorText);
  const reducedMotion = rules.some((r) => r.conditionText && r.conditionText.includes("prefers-reduced-motion"));
  const transitionAll = rules.filter((r) => r.style && /(^|\s|,)all(\s|$)/.test(r.style.transitionProperty || "")).map((r) => r.selectorText);
  const hoverUngated = rules.filter((r) => r.selectorText && r.selectorText.includes(":hover") && !(r.parentRule && r.parentRule.conditionText && r.parentRule.conditionText.includes("hover"))).map((r) => r.selectorText);

  // 3. Structure
  const headings = [...document.querySelectorAll("h1,h2,h3,h4")].filter(visible).map((h) => h.tagName + " " + h.textContent.trim());
  const landmarks = [...document.querySelectorAll("main,nav,aside,header,footer,[role=main],[role=navigation],[role=region]")].map((n) => n.tagName.toLowerCase() + (n.getAttribute("aria-label") ? `[${n.getAttribute("aria-label")}]` : ""));
  const skipLink = !!document.querySelector('a[href="#main"], a.skip-link');
  const scrollRegions = [...document.querySelectorAll("*")].filter((n) => { const cs = getComputedStyle(n); return /(auto|scroll)/.test(cs.overflowX + cs.overflowY) && n.scrollWidth > n.clientWidth + 1 && !n.querySelector("a,button,input"); }).map(label);
  const truncated = [...document.querySelectorAll("*")].filter((n) => visible(n) && getComputedStyle(n).textOverflow === "ellipsis" && n.scrollWidth > n.clientWidth + 1).map((n) => ({ el: label(n), title: n.getAttribute("title") || n.closest("[title]")?.getAttribute("title") || null }));
  const smallText = [...new Set([...document.querySelectorAll("body *")].filter((n) => visible(n) && [...n.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim()) && parseFloat(getComputedStyle(n).fontSize) < 12).map(label))];

  return {
    contrastFails: contrast.filter((c) => !c.pass),
    contrastPasses: contrast.filter((c) => c.pass).length,
    contrastAll: contrast,
    noName, small, focusRules, outlineNone, reducedMotion, transitionAll, hoverUngated,
    headings, landmarks, skipLink, scrollRegions, truncated, smallText,
    overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
  };
})()
