"use strict";

const byId = id => document.getElementById(id);
const { forms, longForms, sections } = StudyPlanner;
let state = StudyPlanner.initial();
let readGeneration = 0;

function add(tag, parent, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  parent.append(node);
  return node;
}

function describeExposure(form, section) {
  const result = StudyPlanner.exposure(state, form, section);
  const parts = [];
  if (result.reports.length) parts.push(result.complete ? "Phasen abgeschlossen" : "Teilweise bearbeitet");
  if (result.manual) parts.push("Manuell bekannt");
  if (result.journal) parts.push("Im Lernzyklus erfasst");
  if (result.reports.some(report => report.materialId !== MINI_FORMS[form].materialId)) parts.push("Frühere Materialversion");
  return { known: result.known, text: parts.join(" · ") || "Keine Nutzung erfasst" };
}

function renderExposure() {
  const grid = byId("exposure-grid");
  grid.replaceChildren();
  const table = add("table", grid);
  table.setAttribute("aria-label", "Aufgabenkenntnis nach Form und Teil");
  const header = add("tr", add("thead", table));
  for (const label of ["Teil", ...forms.map(form => "Form " + form)]) add("th", header, label).scope = "col";
  const tbody = add("tbody", table);
  for (const section of sections) {
    const row = add("tr", tbody);
    add("th", row, section).scope = "row";
    for (const form of forms) {
      const cell = add("td", row);
      const caption = add("span", cell, "", "exposure-status");
      const showCaption = () => {
        const current = describeExposure(form, section);
        caption.textContent = current.text;
        caption.dataset.known = String(current.known);
      };
      showCaption();
      const id = StudyPlanner.taskId(form, section);
      const label = add("label", cell, "", "check");
      const checkbox = add("input", label);
      checkbox.type = "checkbox";
      checkbox.checked = state.manual.includes(id);
      checkbox.setAttribute("aria-label", `Form ${form} ${section} anderswo kennengelernt`);
      label.append("Anderswo kennengelernt");
      checkbox.addEventListener("change", () => {
        if (checkbox.checked && !state.manual.includes(id)) state.manual.push(id);
        if (!checkbox.checked) state.manual = state.manual.filter(item => item !== id);
        showCaption();
        renderPlan();
      });
    }
  }
}

function renderHistory() {
  const list = byId("report-list");
  list.replaceChildren();
  if (!state.reports.length) add("li", list, "Noch kein Protokoll.");
  for (const report of state.reports) {
    const type = report.end === "Offen – Zwischenstand" ? "Zwischenstand" : "Abschlussprotokoll";
    const row = add("li", list, `${report.name} · ${StudyPlanner.formLabel(report)} · ${StudyPlanner.modeLabel(report)} · ${report.scope} · ${type}`);
    if (forms.includes(report.form) && report.materialId !== MINI_FORMS[report.form].materialId) add("span", row, " · Frühere Materialversion");
    if (longForms.includes(report.form)) {
      const detail = add("details", row, "", "report-evidence");
      add("summary", detail, "Aufgaben und Originaldateien · " + report.id);
      const tasks = add("ul", detail);
      for (const [key, outcome] of Object.entries(report.tasks)) add("li", tasks, `${key} · ${outcome}`);
      if (report.reviewed.length) add("p", detail, "Geöffnete Lösungen oder Leitfäden · " + report.reviewed.join(", "));
      if (report.recordings.length) {
        add("p", detail, "Verzeichnete Originalaufnahmen");
        const list = add("ul", detail);
        for (const name of report.recordings) add("li", list, name);
      }
    }
  }
  const observations = byId("observations");
  observations.replaceChildren();
  for (const section of sections) {
    const card = add("section", observations, "", "observation");
    add("h3", card, section);
    const report = StudyPlanner.latest(state, section);
    add("p", card, report ? `${StudyPlanner.formLabel(report)} · ${StudyPlanner.modeLabel(report)} · ${report.start.slice(0, 10)} · ${report.phases[section]} · ${report.name}` : "Noch kein Protokoll für diesen Teil.", "notice");
    const suggestions = StudyPlanner.priorSuggestion(state, section);
    if (suggestions.length) add("p", card, "Selbstpriorität aus Protokoll · " + suggestions.join(" / "));
    const label = add("label", card, `Eigener oder Coach-Befund · ${section}`, "field");
    const input = add("textarea", label, "", "short");
    input.value = state.observations[section];
    input.addEventListener("input", () => { state.observations[section] = input.value; });
  }
}

function renderLongCoverage() {
  const container = byId("long-coverage");
  container.hidden = !state.reports.some(report => longForms.includes(report.form));
  const grid = byId("long-grid");
  grid.replaceChildren();
  if (container.hidden) return;
  const table = add("table", grid);
  table.setAttribute("aria-label", "Abgegebene Phasen der längeren Übungen");
  const header = add("tr", add("thead", table));
  for (const label of ["Teil", ...longForms]) add("th", header, label).scope = "col";
  const tbody = add("tbody", table);
  for (const section of sections) {
    const row = add("tr", tbody);
    add("th", row, section).scope = "row";
    for (const form of longForms) {
      const cell = add("td", row);
      cell.dataset.form = form;
      const result = StudyPlanner.longCoverage(state, form, section);
      if (!result) { add("p", cell, "Kein Protokoll"); continue; }
      add("strong", cell, `${result.completed} von ${result.total} Phasen abgegeben`);
      add("p", cell, `${result.report.start.slice(0, 10)} · ${result.report.phases[section]}`);
      const delivery = StudyPlanner.deliveryLabel(result.report);
      if (delivery) add("p", cell, delivery);
      add("p", cell, "Versuchs-ID " + result.report.id, "notice");
    }
  }
}

function renderPlan() {
  const validMinutes = StudyPlanner.validMinutes(byId("minutes").valueAsNumber);
  const validDate = TestDaFResults.validDate(byId("plan-date").value);
  const valid = validMinutes && validDate;
  byId("minutes-error").hidden = validMinutes;
  byId("plan-date-error").hidden = validDate;
  byId("save-plan").disabled = byId("save-handoff").disabled = !valid;
  const target = byId("schedule");
  target.replaceChildren();
  const totals = byId("totals");
  totals.textContent = "";
  const reserved = byId("reserve-notice");
  reserved.hidden = !state.reserve;
  if (state.reserve) {
    const known = sections.some(section => StudyPlanner.exposure(state, state.reserve, section).known);
    reserved.textContent = known ? `Form ${state.reserve} enthält bereits bekannte Aufgaben und bleibt von der Auswahl ausgenommen.` :
      `Form ${state.reserve} bleibt für einen späteren Versuch reserviert.`;
  }
  byId("cue-notice").hidden = !forms.some(form => StudyPlanner.exposure(state, form, "Sprechen").known);
  if (!valid) return;
  const result = StudyPlanner.plan(state);
  for (const row of result.rows) {
    const card = add("section", target, "", "plan-card");
    add("h3", card, row.section + " · " + row.minutes + " Min.");
    if (row.goal) add("p", card, "Lernziel · " + row.goal, "cycle-goal");
    if (row.repair) add("p", card, "Reparatur · " + row.repair);
    if (row.form) {
      add("p", card, `Form ${row.form} · ${state.mode === "digital" ? "Digital" : "Papiernah"}`);
      const link = add("a", card, `Form ${row.form} · ${row.section} öffnen`);
      link.href = StudyPlanner.taskUrl(state, row);
      link.target = "_blank";
      link.rel = "noopener";
    } else if (row.needsMaterial) {
      const transferFolders = ["reading", "listening", "writing", "speaking"];
      const link = add("a", card, "Weitere Aufgaben für diesen Teil");
      link.href = `../testdaf-${transferFolders[sections.indexOf(row.section)]}-transfer/start.md`;
      link.target = "_blank";
      link.rel = "noopener";
    }
    if (row.cycleId) {
      const link = add("a", card, "Lernzyklus ansehen");
      link.href = "#cycle-" + row.cycleId;
      link.addEventListener("click", () => { byId("cycle-" + row.cycleId).open = true; });
    }
    add("p", card, row.reason, "notice");
  }
  totals.textContent = `${result.used} von ${state.minutes} Minuten geplant · ${result.remaining} Minuten verfügbar.`;
}

function refresh() {
  for (const field of ["mode", "minutes", "priority", "reserve"]) byId(field).value = state[field];
  byId("plan-date").value = state.planDate;
  renderExposure();
  renderHistory();
  renderLongCoverage();
  refreshResults();
  renderCycles();
  renderPlan();
}

function showImport(message, issues = []) {
  byId("import-status").textContent = message;
  const list = byId("import-issues");
  list.replaceChildren();
  list.hidden = !issues.length;
  for (const issue of issues) add("li", list, issue);
}

byId("reports").addEventListener("change", async event => {
  const generation = ++readGeneration;
  const files = [...event.target.files];
  event.target.value = "";
  if (!files.length) return;
  showImport("Protokolle werden gelesen.");
  const parsed = await Promise.all(files.map(async file => {
    try { return StudyPlanner.parseFile(file.name, await file.text()); }
    catch { return { reports: [], issues: [`${file.name} · Datei konnte nicht gelesen werden.`] }; }
  }));
  if (generation !== readGeneration) return;
  const before = state.reports.length;
  state.reports = StudyPlanner.mergeReports(state.reports, parsed.flatMap(result => result.reports));
  showImport(`${state.reports.length - before} neue Protokolle erfasst · ${state.reports.length} insgesamt.`,
    parsed.flatMap(result => result.issues));
  refresh();
});

byId("restore").addEventListener("change", async event => {
  const generation = ++readGeneration;
  const file = event.target.files[0];
  event.target.value = "";
  if (!file) return;
  try {
    const loaded = JSON.parse(await file.text());
    if (generation !== readGeneration) return;
    if (!StudyPlanner.validateState(loaded)) throw new Error("Invalid study record");
    state = StudyPlanner.restoreState(loaded);
    resetResultEditor();
    resetCycleEditors();
    showImport(`Lernstand geladen · ${state.reports.length} Protokolle.`);
    refresh();
  } catch {
    if (generation === readGeneration) showImport("Der Lernstand konnte nicht geladen werden. Der aktuelle Stand bleibt erhalten.");
  }
});

for (const field of ["mode", "priority", "reserve"]) byId(field).addEventListener("change", event => {
  state[field] = event.target.value;
  renderPlan();
});
byId("minutes").addEventListener("input", event => {
  if (StudyPlanner.validMinutes(event.target.valueAsNumber)) state.minutes = event.target.valueAsNumber;
  renderPlan();
});
byId("plan-date").addEventListener("input", event => {
  if (TestDaFResults.validDate(event.target.value)) state.planDate = event.target.value;
  renderPlan();
});

function download(text, filename, type) {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const link = add("a", document.body);
  link.href = url;
  link.download = filename;
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
byId("save-plan").addEventListener("click", () => download(JSON.stringify(state, null, 2) + "\n", "testdaf-lernstand.json", "application/json"));
byId("save-handoff").addEventListener("click", () => download(StudyPlanner.handoff(state), "testdaf-lernplan.md", "text/markdown;charset=utf-8"));

initializeResultsUI();
initializeCyclesUI();
refresh();
