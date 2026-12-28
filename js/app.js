// Builder page. The badges themselves are drawn by /api/badge.
const $ = id => document.getElementById(id);
const GROUPS = {
  fields: ["label","message","icon"],
  hidden: ["preset"],
  extra: ["mono","progress","level","rating","until"],
  shape: ["width","height","background","iconStyle","style","theme","anim","speed"],
  colors: ["color","labelColor","textColor","labelTextColor","iconColor","gradient","labelGradient","border"],
  look: ["font","bold","case","pad","radius","borderWidth","scale"],
  live: ["github","repo","user"] };
const COLORS = GROUPS.colors;
const NUMBERS = { width: [8,1200,1], height: [8,1200,1], speed: [.25,4,.25], progress: [0,100,1], level: [1,5,1], rating: [1,5,1], pad: [0,24,1], radius: [0,18,1], borderWidth: [0,4,.5], scale: [.5,4,.25] };
const PERSONAL = ["width","height","background","iconStyle","style","theme","anim","speed",...COLORS,...GROUPS.look];
let library = [], view = "", inputs = {}, catalog, category = "all", picked = [];
const link = params => `${location.origin}/api/badge?${params}`;
const params = () => { const p = new URLSearchParams(); for (const [k, e] of Object.entries(inputs)) if (e.value) p.set(k, e.value); return p; };
// alt text should say what the badge says, screen readers read it out
const altText = () => [inputs.label.value, inputs.message.value].filter(Boolean).join(": ") || inputs.preset.value || "badge";
const esc = s => s.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;");
function snippet(u, alt = altText()) {
  const to = $("target").value.trim(), format = $("format").value;
  if (format === "URL") return u;
  if (format === "HTML") {
    const img = `<img src="${esc(u)}" alt="${esc(alt)}">`;
    return to ? `<a href="${esc(to)}">${img}</a>` : img;
  }
  const img = `![${alt.replace(/[\[\]]/g, "")}](${u})`;
  return to ? `[${img}](${to.replaceAll(")", "%29")})` : img;
}
const stackUrl = () => { const p = new URLSearchParams({ stack: picked.join(",") }); for (const k of PERSONAL) if (inputs[k].value) p.set(k, inputs[k].value); return link(p); };
const FEATURED = ["sigil","flat","pill","pixel","neon","keycap","icon","icon-pixel"];
let allStyles = false, timer;
function thumbs() {
  for (const b of $("styles").children) {
    b.hidden = !allStyles && !FEATURED.includes(b.dataset.style) && b.dataset.style !== inputs.style.value;
    const p = params(); p.set("style", b.dataset.style);
    if (!b.hidden) b.firstChild.src = link(p);
  }
}
function picks() {
  const q = $("pick").value.trim().toLowerCase();
  const all = [...Object.entries(catalog.presets).filter(([, p]) => p.icon === "logo"), ...library.map(([id, message]) => [id, { message }])];
  const found = all.filter(([id, p]) => `${id} ${p.message}`.toLowerCase().includes(q)).sort((a, b) => (b[0] === q) - (a[0] === q)).slice(0, 24);
  $("picks").replaceChildren(...found.map(([id, p]) => {
    const b = document.createElement("button"); b.type = "button"; b.title = p.message;
    b.append(picture(`preset=${id}&style=icon`, p.message), p.message);
    b.onclick = () => choose(id);
    return b;
  }));
  if (!found.length) $("picks").textContent = "No logo found. Fill in the two text fields below instead.";
}
$("pick").oninput = picks;
$("more").onclick = () => { allStyles = !allStyles; $("more").textContent = allStyles ? "Show fewer styles" : "Show all styles"; thumbs(); };
function update() {
  clearTimeout(timer); timer = setTimeout(thumbs, 250);
  $("preview").src = link(params()); $("preview").classList.toggle("sized", !!(inputs.width.value || inputs.height.value)); $("code").value = snippet(link(params()));
  for (const b of $("styles").children) b.setAttribute("aria-pressed", b.dataset.style === (inputs.style.value || "sigil"));
  $("add").disabled = !inputs.preset.value; $("add").title = "Pick a ready-made badge first"; drawStack();
}
function drawStack() {
  $("stackbox").hidden = !picked.length;
  if (!picked.length) return;
  $("tray").src = stackUrl();
  $("chips").replaceChildren(...picked.map(id => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = `${id} ×`; b.setAttribute("aria-label", `Remove ${id}`);
    b.onclick = () => { picked = picked.filter(x => x !== id); update(); };
    return b;
  }));
}
function field(group, name, options) {
  const label = document.createElement("label"), input = document.createElement(options ? "select" : "input");
  if (options) for (const o of ["", ...options]) input.add(new Option(o || "default", o));
  if (NUMBERS[name]) { [input.min, input.max, input.step] = NUMBERS[name]; input.type = "number"; }
  input.oninput = update; inputs[name] = input;
  label.append(name.replace(/([A-Z])/g, " $1"));
  if (COLORS.includes(name)) {
    const wrap = document.createElement("span"), picker = document.createElement("input");
    wrap.className = "color"; picker.type = "color"; picker.setAttribute("aria-label", `Pick ${name}`);
    picker.oninput = () => { input.value = picker.value.slice(1); update(); };
    input.placeholder = "default"; wrap.append(picker, input); label.append(wrap);
  } else label.append(input);
  $(group).append(label);
}
let cells = [], size = 8;
function readGrid() {
  const rows = []; for (let r = 0; r < size; r++) rows.push(cells.slice(r * size, (r + 1) * size).reduce((n, c) => n * 2 + c.classList.contains("on"), 0));
  return rows.some(Boolean) ? rows.map(n => n.toString(16).padStart(size / 4, "0")).join("") : "";
}
function drawGrid(hex = "") {
  if (hex.length === 64) size = 16; else if (hex.length === 16) size = 8;
  $("size").value = size; $("grid").style.gridTemplateColumns = `repeat(${size},1fr)`;
  cells = Array.from({ length: size * size }, (_, i) => {
    const c = document.createElement("i"), r = Math.floor(i / size), w = size / 4;
    if (hex && parseInt(hex.slice(r * w, r * w + w), 16) >> (size - 1 - i % size) & 1) c.className = "on";
    return c;
  });
  $("grid").replaceChildren(...cells);
}
const store = () => { inputs.px.value = readGrid(); if (inputs.px.value && inputs.icon.value === "none") inputs.icon.value = ""; update(); };
let pen = null;
const paint = e => { const c = document.elementFromPoint(e.clientX, e.clientY); if (pen !== null && cells.includes(c)) { c.classList.toggle("on", pen); store(); } };
$("grid").onpointerdown = e => { if (!cells.includes(e.target)) return; e.preventDefault(); e.target.releasePointerCapture(e.pointerId); pen = !e.target.classList.contains("on"); paint(e); };
$("grid").onpointermove = paint;
addEventListener("pointerup", () => pen = null); addEventListener("pointercancel", () => pen = null);
$("size").onchange = () => { size = +$("size").value; drawGrid(); store(); };
$("invert").onclick = () => { for (const c of cells) c.classList.toggle("on"); store(); };
$("erase").onclick = () => { drawGrid(); $("upload").value = ""; store(); };
$("upload").onchange = async () => {
  const file = $("upload").files[0]; if (!file) return;
  const image = new Image(); image.src = URL.createObjectURL(file);
  try { await image.decode(); } catch { return; }
  size = 16; drawGrid();
  const canvas = document.createElement("canvas"); canvas.width = canvas.height = 16;
  const ctx = canvas.getContext("2d"), w = image.width || 16, h = image.height || 16, k = 16 / Math.max(w, h);
  ctx.drawImage(image, (16 - w * k) / 2, (16 - h * k) / 2, w * k, h * k);
  const d = ctx.getImageData(0, 0, 16, 16).data, clear = d.some((v, i) => i % 4 === 3 && v < 128);
  cells.forEach((c, i) => c.classList.toggle("on", clear ? d[i * 4 + 3] >= 128 : d[i * 4] + d[i * 4 + 1] + d[i * 4 + 2] < 384));
  URL.revokeObjectURL(image.src); store();
};
function button(parent, content, onclick) { const b = document.createElement("button"); b.type = "button"; b.append(content); b.onclick = onclick; $(parent).append(b); return b; }
function picture(query, alt) { const i = new Image(); i.loading = "lazy"; i.alt = alt; i.src = link(query); return i; }
function filter() {
  const q = $("search").value.trim().toLowerCase();
  let shown = 0;
  for (const b of $("gallery").children) {
    b.hidden = !(b.dataset.text.includes(q) && (category === "all" || b.dataset.cat === category));
    if (!b.hidden) shown++;
  }
  $("count").textContent = shown ? `${shown} shown` : "Nothing matches. Try a shorter word, or make your own above.";
}
const clearFields = () => { Object.values(inputs).forEach(e => e.value = ""); drawGrid(); };
const choose = id => { const keep = [...PERSONAL, "px"].map(k => [k, inputs[k].value]); clearFields(); for (const [k, v] of keep) inputs[k].value = v; drawGrid(inputs.px.value); inputs.preset.value = id; update(); };
fetch("/api/badge?list=1").then(r => r.json()).then(c => {
  catalog = c;
  const options = { background: ["none"], iconStyle: ["pixel", "smooth"], style: c.styles, theme: c.themes, icon: ["none", "mono", "sigil", "logo", ...c.icons], anim: c.animations, github: c.github, font: c.fonts, bold: ["1"], case: ["upper", "lower"] };
  for (const [group, names] of Object.entries(GROUPS)) for (const name of names) field(group, name, options[name]);
  inputs.px = document.createElement("input"); drawGrid();
  for (const style of c.styles) {
    const b = button("styles", new Image(), () => { inputs.style.value = style; update(); });
    b.firstChild.alt = ""; b.dataset.style = style; b.append(style);
  }
  for (const [id, p] of Object.entries(c.presets)) {
    const b = button("gallery", picture(`preset=${id}`, p.message), () => { choose(id); $("bench").scrollIntoView(); });
    b.append(Object.assign(document.createElement("span"), { textContent: p.message }));
    b.title = `Edit ${p.message}`; b.dataset.cat = p.category; b.dataset.text = `${id} ${p.message}`.toLowerCase();
  }
  for (const name of ["all", ...new Set(Object.values(c.presets).map(p => p.category))]) {
    const b = button("cats", name, () => { category = name; for (const o of $("cats").children) o.setAttribute("aria-pressed", o === b); filter(); });
    b.setAttribute("aria-pressed", name === "all");
  }
  const saved = new URLSearchParams(location.hash.slice(1));
  if ([...saved].length) { for (const [k, v] of saved) if (inputs[k]) inputs[k].value = v; drawGrid(inputs.px.value); }
  else { inputs.preset.value = "python"; inputs.style.value = "sigil"; }
  for (const id of ["python","rust","java","typescript","css","sql","swift","ruby","haskell","bash","elm","docker"])
    $("parade").append(picture(`preset=${id}&style=icon-pixel&anim=float&speed=${(.5 + Math.random() / 2).toFixed(2)}`, ""));
  history.replaceState(null, "", location.pathname); // keep the address clean
  update(); filter(); picks();
  fetch("/api/badge?list=logos").then(r => r.json()).then(list => {
    library = list;
    $("pick").placeholder = `Search ${list.length + Object.keys(c.presets).length} badges and logos…`;
    picks();
  });
}).catch(() => { $("code").value = "Could not load the catalog. Reload the page."; });
const copy = (id, text) => { const b = $(id), old = b.textContent; navigator.clipboard.writeText(text).then(() => { b.textContent = "Copied"; setTimeout(() => b.textContent = old, 1500); }, () => { $("code").value = text; $("code").select(); }); };
$("search").oninput = filter;
for (const b of document.querySelectorAll("[data-view]")) b.onclick = () => {
  view = b.dataset.view;
  for (const o of document.querySelectorAll("[data-view]")) o.setAttribute("aria-pressed", o === b);
  Object.keys(catalog.presets).forEach((id, i) => $("gallery").children[i].firstChild.src = link(`preset=${id}${view && "&style=" + view}`));
};
$("copyshown").onclick = () => copy("copyshown", Object.entries(catalog.presets)
  .filter((_, i) => !$("gallery").children[i].hidden)
  .map(([id, p]) => `![${p.message}](${link(`preset=${id}${view && "&style=" + view}`)})`).join(" "));
function save(blob, name) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
const current = () => fetch(link(params())).then(r => r.text());
$("svg").onclick = async () => save(new Blob([await current()], { type: "image/svg+xml" }), "badge.svg");
$("png").onclick = async () => {
  const image = new Image(), url = URL.createObjectURL(new Blob([await current()], { type: "image/svg+xml" }));
  image.src = url; await image.decode();
  const c = document.createElement("canvas"); c.width = image.width * 4; c.height = image.height * 4;
  c.getContext("2d").drawImage(image, 0, 0, c.width, c.height);
  URL.revokeObjectURL(url); c.toBlob(b => save(b, "badge.png"));
};
$("format").onchange = update;
$("target").oninput = update;
$("share").onclick = () => copy("share", `${location.origin}/#${params()}`);
for (const b of document.querySelectorAll("[data-mat]")) b.onclick = () => {
  $("mat").className = b.dataset.mat;
  for (const o of document.querySelectorAll("[data-mat]")) o.setAttribute("aria-pressed", o === b);
};
addEventListener("keydown", e => {
  if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); $("search").focus(); }
});
$("copy").onclick = () => copy("copy", $("code").value);
$("copystack").onclick = () => copy("copystack", snippet(stackUrl()));
$("add").onclick = () => { const id = inputs.preset.value; if (id && picked.length < 30 && !picked.includes(id)) { picked.push(id); update(); } else $("search").focus(); };
$("clear").onclick = () => { picked = []; update(); };
$("random").onclick = () => { const any = a => a[Math.floor(Math.random() * a.length)]; choose(any(Object.keys(catalog.presets))); inputs.style.value = any(catalog.styles); inputs.anim.value = any(catalog.animations); update(); };
$("reset").onclick = () => { clearFields(); update(); };
// menu links scroll without adding #section to the address
for (const a of document.querySelectorAll('a[href^="#"]')) a.onclick = e => { e.preventDefault(); $(a.hash.slice(1)).scrollIntoView(); };
