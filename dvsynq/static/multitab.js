/* DVSynq multi-tab command mode + tab colours.
   Multi-tab (Ctrl+Shift+B): pick target tabs with colour chips / site folder / All / None / Invert, then
     Type    - Enter types the command into every selected terminal (dangerous commands ask first)
     Collect - Enter runs it on every selected tab in parallel (exec channel) -> Multi-run panel, side by side, diffs highlighted
     #...    - DVSynq Brain writes/runs the command on the selected tabs (run_on_many) and compares the results.  */
"use strict";

S.multiTab = false;
S.multiMode = (() => { try { return localStorage.getItem("dvs-multimode") || "type"; } catch (e) { return "type"; } })();
const TAB_COLOURS = ["#00E5FF", "#A855F7", "#2EE59D", "#FFB020", "#FF5D7A", "#3B82F6", "#F472B6", "#A3E635",
  "#FB923C", "#22D3EE", "#C084FC", "#FACC15", "#14B8A6", "#F87171", "#818CF8", "#4ADE80"];

function connectedTabs() { return S.order.filter(id => S.tabs.get(id).info.status === "connected"); }
function setMultiTab(on) {
  S.multiTab = !!on;
  $("#multibar").hidden = !S.multiTab;
  $("#btn-multitab").classList.toggle("on", S.multiTab);
  document.documentElement.classList.toggle("cmdbar-off", !S.multiTab && (S.settings || {}).show_cmdbar === false);   // multi-tab needs the bar
  requestAnimationFrame(() => S.tabs.forEach(fitTab));
  document.body.classList.toggle("multitab", S.multiTab);
  if (S.multiTab && !selectedTabs().length) { const a = S.active; if (a && S.tabs.has(a)) S.tabs.get(a).sel = true; }
  renderTabbar(); renderMultibar(); sendUI();
  if (S.multiTab) $("#cmd-input").focus();
}
function setMultiMode(m) {
  S.multiMode = m === "collect" ? "collect" : "type";
  try { localStorage.setItem("dvs-multimode", S.multiMode); } catch (e) { }
  renderMultibar();
}
function renderMultibar() {
  const chips = $("#mt-chips"); if (!chips) return;
  $$("#mt-mode button").forEach(b => b.classList.toggle("on", b.dataset.m === S.multiMode));
  chips.innerHTML = S.order.map(id => {
    const t = S.tabs.get(id), i = t.info, c = i.color || "var(--mut)";
    return `<button type="button" class="mt-chip ${t.sel ? "on" : ""} ${i.status !== "connected" ? "off" : ""}" data-tid="${id}" style="--tc:${esc(c)}" title="${esc(i.title)} - ${esc(i.username ? i.username + "@" : "")}${esc(i.host || "")} [${esc(i.status)}]">${esc(i.title)}</button>`;
  }).join("") || `<span class="muted small">no tabs open</span>`;
  const sel = selectedTabs().filter(id => S.tabs.get(id).info.status === "connected");
  $("#mt-count").textContent = `${sel.length} of ${connectedTabs().length} selected`;
  const leaf = S.order.map(id => (S.state.sessions.sessions.find(x => x.id === S.tabs.get(id).info.session_id) || {}).folder).filter(Boolean);
  const folders = [...new Set(leaf.flatMap(f => f.split("/").map((_, k, a) => a.slice(0, k + 1).join("/"))))].sort();   // PROD, PROD/ALPHA, ...
  const fs = $("#mt-folder"), cur = fs.value;
  fs.innerHTML = `<option value="">Site folder…</option>` + folders.map(f => `<option ${f === cur ? "selected" : ""}>${esc(f)}</option>`).join("");
  const inp = $("#cmd-input");
  inp.placeholder = S.multiTab
    ? (S.multiMode === "collect" ? `Collect: Enter runs on ${sel.length} tab(s) in parallel, results side by side.  # = ask Brain to do it on these tabs`
      : `Type: Enter types into ${sel.length} tab(s).  # = ask Brain to run and compare on these tabs`)
    : "Command bar - Enter sends to target.  Start with # to ask AI for a command.";
  const dot = $("#cmd-tabdot");
  if (dot) {
    const ids = S.multiTab ? sel : [S.active].filter(Boolean);
    dot.innerHTML = ids.slice(0, 8).map(id => `<i style="background:${esc(S.tabs.get(id)?.info.color || "var(--mut)")}" title="${esc(S.tabs.get(id)?.info.title || "")}"></i>`).join("") + (ids.length > 8 ? `<b>+${ids.length - 8}</b>` : "");
  }
}
$("#btn-multitab").onclick = () => setMultiTab(!S.multiTab);
$("#mt-mode").addEventListener("click", e => { const b = e.target.closest("[data-m]"); if (b) setMultiMode(b.dataset.m); });
$("#mt-chips").addEventListener("click", e => {
  const b = e.target.closest("[data-tid]"); if (!b) return;
  const t = S.tabs.get(b.dataset.tid); if (!t) return;
  if (e.altKey) { activate(t.id); return; }
  t.sel = !t.sel; renderTabbar(); renderMultibar(); sendUI();
});
$("#mt-all").onclick = () => { connectedTabs().forEach(id => S.tabs.get(id).sel = true); renderTabbar(); renderMultibar(); sendUI(); };
$("#mt-none").onclick = () => { S.order.forEach(id => S.tabs.get(id).sel = false); renderTabbar(); renderMultibar(); sendUI(); };
$("#mt-inv").onclick = () => { S.order.forEach(id => { const t = S.tabs.get(id); t.sel = !t.sel && t.info.status === "connected"; }); renderTabbar(); renderMultibar(); sendUI(); };
$("#mt-folder").onchange = e => {
  const f = e.target.value; if (!f) return;
  for (const id of S.order) {
    const t = S.tabs.get(id), s = S.state.sessions.sessions.find(x => x.id === t.info.session_id);
    t.sel = !!s && (s.folder === f || (s.folder || "").startsWith(f + "/")) && t.info.status === "connected";
  }
  renderTabbar(); renderMultibar(); sendUI();
};

async function confirmDanger(cmd, targets) {
  const c = await post("/api/classify", { command: cmd });
  if (c.risk !== "dangerous") return true;
  return new Promise(res => {
    modal("⚠ Dangerous command on several tabs", `<p>You are about to run on <b>${targets.length}</b> tab(s):</p>
      <pre class="out">${esc(cmd)}</pre><ul>${(c.impact || []).map(x => `<li class="fail-t">${esc(x)}</li>`).join("")}</ul>
      <p>${targets.map(id => `<span class="mt-chip on" style="--tc:${esc(S.tabs.get(id).info.color || "var(--mut)")}">${esc(S.tabs.get(id).info.title)}</span>`).join(" ")}</p>`,
      [["Cancel", "", async () => { res(false); return true; }], ["Run on all of them", "danger", async () => { res(true); return true; }]],
      { onclose: () => res(false) });
  });
}
const multiSend = guard(async cmd => {
  const ids = selectedTabs().filter(id => S.tabs.get(id).info.status === "connected");
  if (!ids.length) return toast("Multi-tab: tick at least one connected tab (chips above the command bar)", "warn");
  if (!(await confirmDanger(cmd, ids))) return toast("Cancelled", "warn");
  if (S.multiMode === "type") {
    wsSend({ t: "in", tabs: ids, d: cmd + ($("#cmd-enter").checked ? "\r" : ""), hist: "multitab" });
    toast(`Typed into ${ids.length} tab(s)`, "ok", "", 1800);
    return;
  }
  showPanel("multirun");
  $("#mr-cmd").textContent = `$ ${cmd}   ·   running on ${ids.length} tab(s)…`;
  $("#mr-grid").innerHTML = ids.map(id => { const i = S.tabs.get(id).info; return `<div class="mr-card" style="--tc:${esc(i.color || "var(--mut)")}"><div class="mr-h"><b>${esc(i.title)}</b><span class="spinner"></span></div></div>`; }).join("");
  const r = await post("/api/multirun", { tabs: ids, command: cmd, confirmed: true });
  showMultirun(r);
});
function multiAsk(q) {
  const ids = selectedTabs().filter(id => S.tabs.get(id).info.status === "connected");
  if (!ids.length) return toast("Multi-tab: tick at least one connected tab", "warn");
  const names = ids.map(id => `"${S.tabs.get(id).info.title}" (id ${id})`).join(", ");
  askAgent(`Multi-tab request for tabs ${names}: ${q}\nUse run_on_many with tabs=[${ids.map(x => `"${x}"`).join(", ")}] (literal commands, read-only unless I asked for a change), then compare the results per tab in a table and point out every difference.`);
}

// ---- Multi-run results panel
let MR = null;
function showMultirun(r) {
  if (!r || !r.results) return;
  MR = r;
  if (!panelVisible("multirun")) showPanel("multirun");
  const base = (r.results.find(x => !x.error) || {}).stdout || "";
  const baseSet = new Set(base.split("\n"));
  const diffOnly = $("#mr-diff").checked;
  const pill = $("#mr-pill");
  const bad = r.results.filter(x => x.error || (x.exit_code !== 0 && x.exit_code !== null)).length;
  pill.className = "pill " + (bad ? "crit" : r.identical ? "ok" : "warn");
  pill.textContent = bad ? `${bad} failed` : r.identical ? "identical on all tabs" : "outputs differ";
  $("#mr-cmd").textContent = `$ ${r.command}   ·   ${r.results.length} tab(s)${r.source === "agent" ? "   ·   run by DVSynq Brain" : ""}`;
  $("#mr-grid").innerHTML = r.results.map((x, k) => {
    const lines = (x.stdout || "").replace(/\n$/, "").split("\n");
    const body = lines.map(l => { const d = k > 0 && !baseSet.has(l); return diffOnly && !d && k > 0 ? "" : `<div class="${d ? "dl" : ""}">${esc(l) || "&nbsp;"}</div>`; }).join("");
    const ok = !x.error && (x.exit_code === 0);
    return `<div class="mr-card" style="--tc:${esc(x.color || "var(--mut)")}" data-tid="${esc(x.id)}">
      <div class="mr-h"><b title="${esc(x.host)}">${esc(x.title)}</b><span class="pill ${ok ? "ok" : "crit"}">${x.error ? "error" : "exit " + (x.exit_code ?? "?")}</span><span class="muted small">${x.seconds}s</span></div>
      <div class="mr-out">${body}${x.stderr ? `<div class="err">${esc(x.stderr)}</div>` : ""}</div></div>`;
  }).join("");
}
$("#mr-diff").onchange = () => MR && showMultirun(MR);
$("#mr-grid").addEventListener("dblclick", e => { const c = e.target.closest("[data-tid]"); if (c && S.tabs.get(c.dataset.tid)) activate(c.dataset.tid); });
const mrText = () => MR ? MR.results.map(x => `===== ${x.title} (${x.host}) exit ${x.exit_code ?? "?"} =====\n$ ${MR.command}\n${x.stdout || ""}${x.stderr ? "\n[stderr]\n" + x.stderr : ""}`).join("\n\n") : "";
$("#mr-copy").onclick = async () => { await clipWrite(mrText()).catch(() => { }); toast("Copied", "ok", "", 1500); };
$("#mr-save").onclick = () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([mrText()], { type: "text/plain" })); a.download = `multirun_${Date.now()}.txt`; a.click(); };
$("#mr-ai").onclick = () => { if (!MR) return; askAgent(`Compare these results of \`${MR.command}\` across ${MR.results.length} tabs; list every difference per tab, say which tab looks wrong and why, and give literal fix commands:\n\`\`\`\n${mrText().slice(0, 12000)}\n\`\`\``); };

// ---- colour picker for a tab
function colourPicker(t) {
  const m = modal(`Tab colour – ${esc(t.info.title)}`, `<div class="cp-grid">${TAB_COLOURS.map(c => `<button type="button" class="cp" data-c="${c}" style="background:${c}" title="${c}"></button>`).join("")}</div>
    <div class="row" style="margin-top:10px;gap:8px"><label>Custom</label><input type="color" id="cp-custom" value="${esc(t.info.color || "#00E5FF")}">
    <button class="btn small" id="cp-auto" type="button">Auto (next free colour)</button><button class="btn small" id="cp-none" type="button">No colour</button></div>`);
  const set = async c => { await tabAction(t.id, "color", { color: c }); m.close(); };
  m.el.addEventListener("click", e => { const b = e.target.closest("[data-c]"); if (b) set(b.dataset.c); });
  $("#cp-custom", m.el).onchange = e => set(e.target.value);
  $("#cp-auto", m.el).onclick = () => set("auto");
  $("#cp-none", m.el).onclick = () => set("");
}

Object.assign(PANEL_HOOKS, { multirun: () => MR && showMultirun(MR) });
setMultiTab(false);
