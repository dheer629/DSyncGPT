"use strict";
// Only the server decides whether a host or operation is allowed.
let pendingSitePlan = null;
function renderSiteGuard() {
  const bar = $("#site-guard"), info = S.tabs.get(S.active)?.info;
  const managed = !!S.state?.managed, target = info?.target;
  bar.hidden = !managed && !info;
  bar.classList.toggle("managed", managed);
  $("#site-stop").hidden = !managed;
  $("#site-command").hidden = !managed || !target;
  $("#site-label").textContent = !managed ? "Unmanaged · no production lock" :
    S.state.policy_error || (target ? [target.environment, target.site, target.user+"@"+target.host+":"+target.port,
      info.verified_pin ? "Verified SSH · keyboard locked" : "Unverified · locked"].join("  ·  ") : "Managed SSH · select an enrolled host");
  $("#site-label").title = info?.verified_pin || "";
  if (managed) {
    $("#cmdbar button[type=submit]").textContent = "Review";
    $("#mt-mode").style.display = "none";
    $("#multibar .mb-title").textContent = "Sequential review";
    $("#kube-ns").placeholder = "enrolled namespace (required)";
    $("#kube-ctx").placeholder = "enrolled context (required)";
    for (const b of $$("#kube-acts [data-ka]")) {
      b.disabled = !["pods","deploy","svc","pvc","logs","describe","events","rollout_restart","scale"].includes(b.dataset.ka);
      b.title = b.disabled ? "Unavailable in managed mode" : "Review and execute via verified SSH";
    }
    $("#cmd-enter").closest("label").hidden = true;
  }
}
async function stopSitePlan() {
  const plan = pendingSitePlan;
  if (plan) plan.cancelled = true;
  await post("/api/guard/stop", {});
  toast("Pending actions stopped. Check any command already sent.", "warn");
}
$("#site-stop").onclick = guard(stopSitePlan);
$("#site-command").onclick = () => {
  $("#cmdbar").hidden = false;
  $("#cmdbar").style.setProperty("display","flex","important");
  $("#cmd-input").focus();
};
async function siteReview(route, command, kube=null) {
  if (!route || pendingSitePlan) return toast("Select connected targets and finish any open review.", "warn");
  const selection = () => JSON.stringify([S.active, selectedTabs(), S.multiTab, S.multiMode, $("#cmd-target").value]);
  const original = selection();
  const valid = () => routeValid(route) && original === selection() && (kube || $("#cmd-input").value === command);
  const state = pendingSitePlan = {cancelled:false};
  let p;
  try {
    p = await post("/api/guard/prepare", {tabs:route.ids, connections:route.connections, command, kube});
    if (!valid() || state.cancelled) throw Error("Destination changed. Review again.");
  } catch (e) { pendingSitePlan = null; throw e; }
  let index=0, finished=false;
  const rows = p.targets.map((x,i)=>`<li><strong>${esc(x.environment)} · ${esc(x.site)}</strong> · ${esc(x.user)}@${esc(x.host)}:${x.port} · ${esc(x.tab)}
    <span data-outcome>${i ? "Waiting" : "Canary"}</span><details><summary>SSH identity and output</summary><code>${esc(x.pin)}</code><pre></pre></details></li>`).join("");
  const m = modal("Review managed execution", `<p><b>${esc(p.risk)}</b> · ${p.targets.length} target(s) · approval expires in 60 seconds</p>
    <p>Approval executes this command immediately on the indicated group. Stop cancels pending hosts only.</p>
    <pre class="site-cmd">${esc(p.command)}</pre>
    ${p.checks.length ? "<details><summary>Cluster checks before dispatch</summary><pre>"+esc(p.checks.join("\n"))+"</pre></details>" : ""}
    <ol class="site-hosts">${rows}</ol>
    ${p.phrase ? `<p>Service availability may change. Approval applies only to the next group.</p><label>Type <strong>${esc(p.phrase)}</strong> to authorise <input data-phrase autocomplete="off" spellcheck="false"></label>` : ""}
    <label>Stop if output lacks <input data-expected maxlength="128" placeholder="optional literal text" autocomplete="off"></label>
    <label data-group hidden>Next group size (sequential) <select data-count>${[1,2,3,4,5].map(n=>"<option>"+n+"</option>").join("")}</select></label>
    <p role="status" aria-live="polite" data-progress>Verify the destination before dispatch.</p>`, [
      ["Stop pending", "danger", async()=>{if(!finished) await stopSitePlan();return true;}],
      [p.targets.length>1?"Run canary":"Execute reviewed command", "primary", async()=>{
        if (finished || state.cancelled) return true;
        if (!valid()) { await stopSitePlan(); return true; }
        const field=$("[data-phrase]",m.el), note=$("[data-progress]",m.el);
        if (field && field.value!==p.phrase) { note.textContent="Confirmation does not match this site.";field.focus();return false; }
        const phrase=field?.value||"", count=index ? Number($("[data-count]",m.el).value) : 1;
        if(field)field.value="";
        note.textContent="Checking identity and running the reviewed group…";
        let r;
        try { r=await post("/api/guard/step",{id:p.id,index,count,phrase,expected:$("[data-expected]",m.el).value}); }
        catch(e) { finished=true; note.textContent=e.message+" Check prior results before retrying."; finish();return false; }
        for(const x of r.results){
          const item=$$(".site-hosts li",m.el)[index++];
          $("[data-outcome]",item).textContent=x.error?"Stopped":"Passed";
          $("pre",item).textContent=x.stdout+"\n"+x.stderr;
          $("details",item).open=true;
        }
        finished=r.done;
        if(finished){
          note.textContent=r.reason || (r.results.some(x=>x.error)?"Stopped. Verify host state before retrying.":"Completed. All recipients acknowledged success.");
          finish();
          if (!kube && $("#cmd-input").value===command && !r.reason && !r.results.some(x=>x.error)) {
            $("#cmd-input").value=""; S.draftDestination=null;
          }
        } else {
          note.textContent="Check output before continuing. No further host runs until you confirm.";
          $("[data-group]",m.el).hidden=false;
          $(".mf .primary",m.el).textContent="Run next group";
        }
        return false;
      }]
    ],{wide:true,cls:"site-review",onclose:()=>{
      pendingSitePlan=null;
      if(!finished && !state.cancelled) stopSitePlan().catch(e=>toast(e.message,"error"));
    }});
  function finish() {
    $(".mf .primary",m.el).hidden=true;
    $(".mf .danger",m.el).textContent="Close";
  }
}
