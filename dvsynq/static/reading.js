"use strict";
// Changes live on the tab. Reset returns to its configured settings, including fixed rows/columns.
function applyTypography(t) {
  const f = t.format || {}, o = t.term.options, v = t.info.view || {};
  o.fontSize = f.size || +v.font_size || S.settings.font_size;
  o.fontFamily = f.family ? '"' + f.family + '", ' + S.settings.font_family : v.font_family || S.settings.font_family;
  o.fontWeight = f.bold ? "bold" : "normal";
  t.wrap.classList.toggle("term-italic", !!f.italic);
  t.wrap.classList.toggle("term-under", !!f.underline);
}
function syncTypography() {
  const bar = $("#typebar"), t = S.tabs.get(S.active);
  bar.hidden = !t;
  if (!t) return;
  const f = t.format || {}, size = t.term.options.fontSize;
  $("output", bar).value = size + " px";
  $("select", bar).value = f.family || "";
  for (const b of $$("button", bar)) {
    const key = b.dataset.type;
    if (["bold", "italic", "underline"].includes(key)) b.setAttribute("aria-pressed", !!f[key]);
    b.disabled = (key === "minus" && size <= 8) || (key === "plus" && size >= 48);
  }
}
function adjustTypography(key, value) {
  const t = S.tabs.get(S.active);
  if (!t) return;
  if (key === "read") return pageView(t);
  const f = t.format ||= {};
  if (key === "reset") t.format = {};
  else if (key === "family") f.family = value;
  else if (key === "plus" || key === "minus") f.size = Math.max(8, Math.min(48, t.term.options.fontSize + (key === "plus" ? 1 : -1)));
  else f[key] = !f[key];
  applyTypography(t);
  syncTypography();
  requestAnimationFrame(() => fitTab(t));
}
function pageView(t) {
  const buf = t.term.buffer.active, selection = t.term.getSelection();
  const start = Math.max(0, buf.length - 5000);
  let text = selection;
  if (!text) {
    for (let i = start; i < buf.length; i++) {
      const row = buf.getLine(i);
      if (row) text += (i > start && !row.isWrapped ? "\n" : "") + row.translateToString(true);
    }
  }
  const f = {...t.format, size: 17};
  const m = modal("Page view · " + esc(t.info.title),
    '<div class="typebar" role="group" aria-label="Document formatting">' +
    '<select aria-label="Reading font"><option>Segoe UI</option><option>Aptos</option><option>Calibri</option><option>Arial</option><option>Georgia</option><option>Consolas</option></select>' +
    '<button aria-label="Smaller text" data-k="minus">−</button><output></output><button aria-label="Larger text" data-k="plus">+</button>' +
    '<button aria-label="Bold" data-k="bold"><b>B</b></button><button aria-label="Italic" data-k="italic"><i>I</i></button>' +
    '<button aria-label="Underline" data-k="underline"><u>U</u></button><button data-k="copy">Copy text</button></div>' +
    '<div class="sheet"><small></small><article tabindex="0"></article></div>', [], {wide:true, cls:"reader", onclose:()=>t.term.focus()});
  const paper = $("article", m.el), font = $("select", m.el);
  paper.textContent = text.trimEnd();
  $("small", m.el).textContent = selection ? "Selected text · snapshot" : "Terminal snapshot · last " + (buf.length - start) + " rows";
  function paint() {
    Object.assign(paper.style, {fontFamily:'"' + font.value + '", system-ui', fontSize:f.size+"px",
      fontWeight:f.bold?"bold":"normal", fontStyle:f.italic?"italic":"normal", textDecoration:f.underline?"underline":"none"});
    $("output", m.el).value = f.size + " px";
    for (const b of $$("[data-k]", m.el)) if (["bold","italic","underline"].includes(b.dataset.k)) b.setAttribute("aria-pressed", !!f[b.dataset.k]);
  }
  font.onchange = paint;
  for (const b of $$("[data-k]", m.el)) b.onclick = () => {
    const k = b.dataset.k;
    if (k === "copy") return clipWrite(paper.textContent);
    if (k === "plus" || k === "minus") f.size = Math.min(56, Math.max(10, f.size + (k === "plus" ? 1 : -1)));
    else f[k] = !f[k];
    paint();
  };
  paint();
}

// Local fallback for WebView2 installations without a spell service. Keep technical tokens intact.
document.addEventListener("DOMContentLoaded", () => {
  const bar = $("#typebar");
  for (const b of $$("button", bar)) b.onclick = () => adjustTypography(b.dataset.type);
  $("select", bar).onchange = e => adjustTypography("family", e.target.value);
  const input = $("#agent-input"), strip = $("#spelling");
  let dictionary, timer, generation = 0;
  const preferred = {teh:"the",recieve:"receive",seperate:"separate",comand:"command",commnad:"command",
    kubernets:"kubernetes",kubernates:"kubernetes",conection:"connection",trobleshoot:"troubleshoot",
    enviroment:"environment",plese:"please",pleae:"please",speling:"spelling",chek:"check",helo:"hello",
    sugestions:"suggestions",corection:"correction",wroking:"working",availble:"available",configration:"configuration"};
  const ignore = new Set("kubectl kubernetes ssh sftp scp devops yaml json kube nginx helm linux windows telnet dvsynq dsyncgpt pods cli sudo api logs grep namespace namespaces kubeconfig stdin stdout stderr".split(" "));
  function suggest(word, words) {
    if (preferred[word]) return preferred[word];
    if (words.has(word) || ignore.has(word) || word.length < 4) return;
    let best, rank = Infinity;
    function consider(w) {
      if (words.get(w) < rank) { best = w; rank = words.get(w); }
    }
    for (let i=0; i<=word.length; i++) {
      const a=word.slice(0,i), b=word.slice(i);
      if (b.length>1) consider(a+b[1]+b[0]+b.slice(2));
      if (b) consider(a+b.slice(1));
      for (const c of "abcdefghijklmnopqrstuvwxyz") {
        consider(a+c+b);
        if (b) consider(a+c+b.slice(1));
      }
    }
    return best;
  }
  function clear() { generation++; clearTimeout(timer); strip.replaceChildren(); strip.hidden=true; }
  async function scan() {
    const version=generation, raw=input.value;
    if (!raw.trim() || raw.length>6000) return;
    dictionary ||= fetch("/static/vendor/english.txt").then(r=>{if(!r.ok) throw Error(); return r.text();})
      .then(s=>new Map(s.trim().split(/\s+/).map((w,i)=>[w,i]))).catch(()=>new Map());
    const words=await dictionary;
    if (version!==generation || input.value!==raw) return;
    const masked=raw.replace(/\x60[^\x60]*\x60|https?:\/\/\S+|^(?:\s*[$#>]|(?:kubectl|ssh|sudo|git|curl|helm|ls|cd|docker)\s).*$/gmi,m=>" ".repeat(m.length));
    let count=0;
    for (const match of masked.matchAll(/(?:^|[\s("])([A-Za-z]{3,18})(?=$|[\s,!?;:)"]|\.(?:\s|$))/g)) {
      const token=match[1], pos=match.index+match[0].length-token.length;
      if (/[A-Z]/.test(token.slice(1)) || ++count>100) continue;
      let fix=suggest(token.toLowerCase(), words);
      if (!fix) continue;
      if (/^[A-Z]/.test(token)) fix=fix[0].toUpperCase()+fix.slice(1);
      const b=document.createElement("button");
      b.type="button"; b.className="btn small"; b.textContent=token+" → "+fix;
      b.onclick=()=>{
        if (input.value!==raw) return clear();
        input.setRangeText(fix,pos,pos+token.length,"preserve");
        input.focus(); input.dispatchEvent(new Event("input",{bubbles:true}));
      };
      strip.append(b); strip.hidden=false;
      if (strip.childElementCount===3) break;
    }
  }
  function schedule() { clear(); timer=setTimeout(scan,300); }
  input.addEventListener("input",schedule);
  input.addEventListener("focus",()=>{if(strip.hidden) schedule();});
  $("#agent-form").addEventListener("submit",clear);
});
