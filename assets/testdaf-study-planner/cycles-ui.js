"use strict";

let eventCycleId = "";

function cycleOptions(select, choices) {
  for (const [value, label] of Object.entries(choices)) {
    add("option", select, label).value = value;
  }
}

function cycleError(id, message) {
  const error = byId(id);
  error.textContent = message;
  error.hidden = !message;
}

function cycleNextLabel(cycle) {
  return LearningCycles.actions[cycle.nextAction] + (cycle.dueDate ? " · " + cycle.dueDate : "");
}

function scheduleControls(card, cycle) {
  const controls = add("div", card, "", "cycle-schedule setup-grid");
  const action = add("select", add("label", controls, "Nächster Schritt · " + cycle.section, "field"));
  cycleOptions(action, LearningCycles.actions);
  action.value = cycle.nextAction;
  const date = add("input", add("label", controls, "Lerntermin · " + cycle.section, "field"));
  date.type = "date";
  date.value = cycle.dueDate;
  const repairFields = add("div", card, "", "setup-grid cycle-repair-fields");
  const repair = add("textarea", add("label", repairFields, "Reparaturübung für den nächsten Schritt", "field"), "", "short");
  repair.value = cycle.repair;
  const repairMinutes = add("input", add("label", repairFields, "Minuten für die nächste Reparatur", "field"));
  repairMinutes.type = "number";
  repairMinutes.min = "1";
  repairMinutes.max = "10080";
  repairMinutes.step = "1";
  repairMinutes.value = String(cycle.repairMinutes);
  const updateDate = () => {
    date.disabled = action.value === "paused";
    if (date.disabled) date.value = "";
    repairFields.hidden = action.value !== "repair";
  };
  action.addEventListener("change", updateDate);
  updateDate();
  const error = add("p", card, "", "notice form-error");
  error.setAttribute("role", "status");
  error.hidden = true;
  const buttons = add("div", card, "", "actions");
  const change = add("button", buttons, "Planänderung speichern", "quiet");
  change.type = "button";
  change.addEventListener("click", () => {
    const updated = { ...cycle, nextAction: action.value, dueDate: date.value };
    if (action.value === "repair") {
      updated.repair = repair.value.trim();
      updated.repairMinutes = repairMinutes.valueAsNumber;
    }
    const issue = LearningCycles.checkCycle(updated);
    error.hidden = !issue;
    error.textContent = issue;
    if (issue) return;
    Object.assign(cycle, updated);
    renderCycles(cycle.id);
    renderPlan();
    byId("cycle-" + cycle.id).querySelector("summary").focus();
  });
  const log = add("button", buttons, "Lernfortschritt eintragen");
  log.type = "button";
  log.addEventListener("click", () => openEventEditor(cycle));
}

function renderCycles(openId) {
  const target = byId("cycle-list");
  const openIds = new Set([...target.querySelectorAll("details[open]")].map(node => node.id));
  target.replaceChildren();
  if (!state.cycles.length) {
    add("p", target, "Noch kein Lernzyklus erfasst.", "notice");
    return;
  }
  for (const cycle of state.cycles) {
    const card = add("details", target, "", "cycle-card");
    card.id = "cycle-" + cycle.id;
    card.open = cycle.id === openId || openIds.has(card.id);
    add("summary", card, `${cycle.section} · ${cycle.goal} · ${cycleNextLabel(cycle)}`);
    add("p", card, `Erster Befund · ${cycle.observedOn}${cycle.originalMiniForm ? " · Kurztraining " + cycle.originalMiniForm : ""} · ${cycle.evidence}`);
    add("p", card, `Geplante Reparatur · ${cycle.repair} (${cycle.repairMinutes} Minuten)`);
    add("p", card, "Letzte protokollierte Beobachtung · " + LearningCycles.lastObservation(cycle), "notice");
    add("h3", card, "Bisherige Einträge");
    if (cycle.events.length) {
      const log = add("ol", card, "", "cycle-history");
      for (const event of cycle.events) {
        const item = add("li", log);
        const [date, ...lines] = LearningCycles.eventText(event);
        add("strong", item, date);
        for (const line of lines) add("p", item, line);
      }
    } else add("p", card, "Die Reparatur und Nachchecks stehen noch aus.", "notice");
    scheduleControls(card, cycle);
  }
}

function resetCycleEditors() {
  eventCycleId = "";
  byId("cycle-editor").hidden = true;
  byId("event-editor").hidden = true;
  cycleError("cycle-create-error", "");
  cycleError("event-error", "");
}

function openCycleEditor() {
  resetCycleEditors();
  byId("cycle-section").value = state.priority || "Lesen";
  byId("cycle-date").value = TestDaFResults.today();
  for (const id of ["cycle-goal", "cycle-evidence", "cycle-repair", "cycle-due", "cycle-original-form"]) byId(id).value = "";
  byId("cycle-minutes").value = "5";
  byId("cycle-editor").hidden = false;
  byId("cycle-section").focus();
}

function createCycle() {
  const cycle = {
    id: Array.from(crypto.getRandomValues(new Uint8Array(8)), byte => byte.toString(16).padStart(2, "0")).join(""),
    section: byId("cycle-section").value, observedOn: byId("cycle-date").value, originalMiniForm: byId("cycle-original-form").value,
    goal: byId("cycle-goal").value.trim(), evidence: byId("cycle-evidence").value.trim(), repair: byId("cycle-repair").value.trim(),
    repairMinutes: byId("cycle-minutes").valueAsNumber, nextAction: "repair", dueDate: byId("cycle-due").value, events: [],
  };
  const issue = LearningCycles.checkCycle(cycle);
  cycleError("cycle-create-error", issue);
  if (issue) return;
  state.cycles.push(cycle);
  resetCycleEditors();
  renderExposure();
  renderCycles(cycle.id);
  renderPlan();
  byId("cycle-" + cycle.id).querySelector("summary").focus();
}

function formatEventEditor() {
  const check = byId("event-kind").value === "check";
  byId("event-check-fields").hidden = !check;
  byId("event-next").value = check ? "repair" : "check";
  byId("event-due").disabled = false;
}

function openEventEditor(cycle) {
  resetCycleEditors();
  eventCycleId = cycle.id;
  byId("event-cycle-label").textContent = cycle.section + " · " + cycle.goal;
  byId("event-kind").value = cycle.nextAction === "check" ? "check" : "repair";
  byId("event-date").value = TestDaFResults.today();
  for (const id of ["event-minutes", "event-note", "event-task", "event-artifact", "event-conditions", "event-form", "event-due"]) byId(id).value = "";
  byId("event-freshness").value = "unknown";
  byId("event-outcome").value = "unobserved";
  formatEventEditor();
  byId("event-editor").hidden = false;
  byId("event-kind").focus();
}

function storeCycleEvent() {
  const cycle = state.cycles.find(item => item.id === eventCycleId);
  if (!cycle) return;
  const kind = byId("event-kind").value;
  const check = kind === "check";
  const event = {
    kind, date: byId("event-date").value,
    minutes: byId("event-minutes").value === "" ? null : byId("event-minutes").valueAsNumber,
    note: byId("event-note").value.trim(),
    task: check ? byId("event-task").value.trim() : "", artifact: check ? byId("event-artifact").value.trim() : "",
    conditions: check ? byId("event-conditions").value.trim() : "", freshness: check ? byId("event-freshness").value : "",
    outcome: check ? byId("event-outcome").value : "", miniForm: check ? byId("event-form").value : "",
  };
  const nextAction = byId("event-next").value;
  const dueDate = byId("event-due").value;
  const issue = LearningCycles.checkCycle({ ...cycle, nextAction, dueDate, events: [...cycle.events, event] });
  cycleError("event-error", issue);
  if (issue) return;
  cycle.events.push(event);
  cycle.nextAction = nextAction;
  cycle.dueDate = dueDate;
  resetCycleEditors();
  renderExposure();
  renderCycles(cycle.id);
  renderPlan();
  byId("cycle-" + cycle.id).querySelector("summary").focus();
}

function initializeCyclesUI() {
  cycleOptions(byId("event-next"), LearningCycles.actions);
  cycleOptions(byId("event-freshness"), LearningCycles.conditions);
  cycleOptions(byId("event-outcome"), LearningCycles.outcomes);
  byId("new-cycle").addEventListener("click", openCycleEditor);
  byId("store-cycle").addEventListener("click", createCycle);
  byId("cancel-cycle").addEventListener("click", () => { resetCycleEditors(); byId("new-cycle").focus(); });
  byId("event-kind").addEventListener("change", formatEventEditor);
  byId("event-next").addEventListener("change", event => {
    const date = byId("event-due");
    date.disabled = event.target.value === "paused";
    if (date.disabled) date.value = "";
  });
  byId("store-event").addEventListener("click", storeCycleEvent);
  byId("cancel-event").addEventListener("click", () => {
    const cycle = byId("cycle-" + eventCycleId);
    resetCycleEditors();
    cycle?.querySelector("summary").focus();
  });
}
