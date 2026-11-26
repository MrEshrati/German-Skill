"use strict";

let editingResultId = "";

function resultOption(parent, value, label) {
  const option = add("option", parent, label);
  option.value = value;
}

function renderResultHistory() {
  const history = byId("result-history");
  history.hidden = !state.resultRecords.length;
  const target = byId("result-history-grid");
  target.replaceChildren();
  if (history.hidden) return;
  const table = add("table", target);
  const header = add("tr", add("thead", table));
  for (const label of ["Eintrag", ...TestDaFResults.sections]) add("th", header, label).scope = "col";
  const body = add("tbody", table);
  for (const record of state.resultRecords) {
    const row = add("tr", body);
    const caption = add("th", row, TestDaFResults.labelRecord(record));
    caption.scope = "row";
    if (record.source) add("p", caption, record.source, "notice");
    for (const section of TestDaFResults.sections) {
      const cell = add("td", row, TestDaFResults.labelLevel(record.levels[section]));
      if (record.sectionDates) add("p", cell, record.sectionDates[section], "notice");
    }
  }
}

function renderComparison() {
  const record = TestDaFResults.selected(state);
  const comparison = TestDaFResults.compare(record, state.targets, state.minimumFives);
  const target = byId("goal-grid");
  target.replaceChildren();
  const table = add("table", target);
  table.setAttribute("aria-label", "Persönlicher TDN-Zielvergleich");
  const header = add("tr", add("thead", table));
  for (const label of ["Teil", "Mindestziel", "Ergebnis", "Vergleich"]) add("th", header, label).scope = "col";
  const body = add("tbody", table);
  for (const item of comparison.rows) {
    const row = add("tr", body);
    add("th", row, item.section).scope = "row";
    const select = add("select", add("td", row));
    select.setAttribute("aria-label", `Mindestziel ${item.section}`);
    for (const value of [3, 4, 5]) resultOption(select, String(value), "TDN " + value);
    select.value = String(item.target);
    select.addEventListener("change", () => {
      state.targets[item.section] = Number(select.value);
      renderComparison();
      target.querySelector(`[aria-label="Mindestziel ${item.section}"]`).focus();
      renderPlan();
    });
    const actual = add("td", row, TestDaFResults.labelLevel(item.level));
    if (record?.sectionDates) add("p", actual, record.sectionDates[item.section], "notice");
    add("td", row, item.status).dataset.status = item.status;
  }
  const status = byId("result-status");
  status.textContent = record ? `Vergleich der eingetragenen Werte · ${comparison.overall}.` : "Noch kein Prüfungsergebnis für die Planung ausgewählt.";
  if (record && state.minimumFives) status.textContent += ` TDN 5 · ${comparison.fives} von mindestens ${state.minimumFives} · ${comparison.distribution}.`;
  const source = byId("result-source-note");
  source.hidden = !record;
  source.textContent = record ? `${TestDaFResults.labelRecord(record)} · ${TestDaFResults.evidence[record.evidence]} · ${record.source || "Dokumentverweis offen"}` : "";
  byId("edit-result").disabled = !record;
}

function refreshResults() {
  byId("exam-date").value = state.examDate;
  byId("minimum-fives").value = String(state.minimumFives);
  byId("target-reference").value = state.targetReference;
  const select = byId("selected-result");
  select.replaceChildren();
  resultOption(select, "", "Kein Ergebnis für die Planung ausgewählt");
  for (const record of state.resultRecords) resultOption(select, record.id,
    `${TestDaFResults.labelRecord(record)} · ${TestDaFResults.sections.map(section => TestDaFResults.labelLevel(record.levels[section])).join(" / ")}`);
  select.value = state.selectedResultId;
  renderComparison();
  renderResultHistory();
}

function formatRecordEditor() {
  const combined = byId("result-kind").value === "combined";
  byId("result-section-dates").hidden = !combined;
  byId("result-date-label").textContent = combined ? "Ausstellungsdatum" : "Prüfungsdatum";
}

function resetResultEditor(record) {
  editingResultId = record?.id || "";
  byId("result-editor-title").textContent = record ? "Prüfungsergebnis bearbeiten" : "Prüfungsergebnis eintragen";
  byId("result-format").value = record?.format || state.mode;
  byId("result-kind").value = record?.kind || "single";
  byId("result-evidence").value = record?.evidence || "learner";
  byId("result-date").value = record?.date || "";
  byId("result-source").value = record?.source || "";
  for (const [index, section] of TestDaFResults.sections.entries()) {
    byId(`result-level-${index}`).value = record?.levels[section] == null ? "" : String(record.levels[section]);
    byId(`result-sitting-${index}`).value = record?.sectionDates?.[section] || "";
  }
  byId("result-error").hidden = true;
  formatRecordEditor();
  byId("result-editor").hidden = !record;
}

function storeResult() {
  const kind = byId("result-kind").value;
  const levels = Object.fromEntries(TestDaFResults.sections.map((section, index) => {
    const value = byId(`result-level-${index}`).value;
    return [section, value === "" ? null : value === "<3" ? "<3" : Number(value)];
  }));
  const id = editingResultId || Array.from(crypto.getRandomValues(new Uint8Array(8)), byte => byte.toString(16).padStart(2, "0")).join("");
  const record = { id, format: byId("result-format").value, kind, evidence: byId("result-evidence").value,
    date: byId("result-date").value, source: byId("result-source").value.trim(), levels,
    sectionDates: kind === "combined" ? Object.fromEntries(TestDaFResults.sections.map((section, index) => [section, byId(`result-sitting-${index}`).value])) : null };
  const issue = TestDaFResults.checkRecord(record);
  const error = byId("result-error");
  error.hidden = !issue;
  error.textContent = issue;
  if (issue) return;
  const index = state.resultRecords.findIndex(item => item.id === id);
  if (index < 0) state.resultRecords.push(record);
  else state.resultRecords[index] = record;
  state.selectedResultId = id;
  resetResultEditor();
  refreshResults();
  renderPlan();
  byId("selected-result").focus();
}

function initializeResultsUI() {
  for (const [key, label] of Object.entries(TestDaFResults.kinds)) resultOption(byId("result-kind"), key, label);
  for (const [key, label] of Object.entries(TestDaFResults.evidence)) resultOption(byId("result-evidence"), key, label);
  for (const [index, section] of TestDaFResults.sections.entries()) {
    const select = add("select", add("label", byId("result-levels"), `Ergebnis ${section}`, "field"));
    select.id = `result-level-${index}`;
    resultOption(select, "", "Ausstehend");
    resultOption(select, "<3", "Unter TDN 3");
    for (const value of [3, 4, 5]) resultOption(select, String(value), "TDN " + value);
    const date = add("input", add("label", byId("result-dates"), `Prüfungstermin ${section}`, "field"));
    date.id = `result-sitting-${index}`;
    date.type = "date";
  }
  byId("exam-date").addEventListener("change", event => { state.examDate = event.target.value; });
  byId("minimum-fives").addEventListener("change", event => { state.minimumFives = Number(event.target.value); renderComparison(); renderPlan(); });
  byId("target-reference").addEventListener("input", event => { state.targetReference = event.target.value; });
  byId("selected-result").addEventListener("change", event => { state.selectedResultId = event.target.value; renderComparison(); renderPlan(); });
  byId("result-kind").addEventListener("change", formatRecordEditor);
  byId("add-result").addEventListener("click", () => { resetResultEditor(); byId("result-editor").hidden = false; byId("result-format").focus(); });
  byId("edit-result").addEventListener("click", () => { resetResultEditor(TestDaFResults.selected(state)); byId("result-format").focus(); });
  byId("cancel-result").addEventListener("click", () => { resetResultEditor(); byId("add-result").focus(); });
  byId("store-result").addEventListener("click", storeResult);
  resetResultEditor();
}
