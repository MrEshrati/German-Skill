"use strict";

const byId = id => document.getElementById(id);
const content = byId("content");
const actions = byId("actions");
const title = byId("phase-title");
const clock = byId("clock");
const utility = document.querySelector(".utility");
let session;
let run;
let current;
let interval;
let exported = false;
let continuedAttempt;

function rehearsalLink(path) {
  const url = new URL(path, window.location.href);
  url.searchParams.set("attempt", run.id);
  return url.href;
}

function reportFilePrefix(slug = session.slug) {
  const stamp = run.start.toISOString().replaceAll(":", "-");
  return `${session.formSlug || "digitaltraining-1"}-${slug}-${run.id}-${stamp}`;
}

function add(tag, parent, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  parent.append(node);
  return node;
}

function button(text, click, secondary = false) {
  const node = add("button", actions, text, secondary ? "quiet" : "");
  node.type = "button";
  node.addEventListener("click", click);
  return node;
}

function screen(heading, statusText) {
  clearInterval(interval);
  clock.hidden = true;
  title.textContent = heading;
  title.focus();
  content.replaceChildren();
  actions.replaceChildren();
  byId("review")?.replaceChildren();
  const status = add("p", content, statusText, "notice");
  status.setAttribute("role", "status");
  return status;
}

function setup() {
  screen(session.name + " beginnen", session.intro);
  if (continuedAttempt) add("p", content, "Fortsetzung · Versuchs-ID " + continuedAttempt);
  const label = add("label", content, "Bekannte Aufgaben, Hilfsmittel und Einstellungen (optional)", "field");
  const notes = add("textarea", label, "", "short");
  add("p", content, session.storageNotice, "notice");
  if (session.setupLink) {
    const link = add("a", content, session.setupLink.label);
    link.href = session.setupLink.href;
    link.target = "_blank";
    link.rel = "noopener";
  }
  button(session.name + " starten", () => {
    const id = continuedAttempt ||
      Array.from(crypto.getRandomValues(new Uint8Array(8)), byte => byte.toString(16).padStart(2, "0")).join("");
    run = { id, start: new Date(), notes: notes.value, results: [] };
    continuedAttempt = null;
    exported = false;
    utility.hidden = false;
    nextTask();
  });
}

function nextTask() {
  const task = session.tasks[run.results.length];
  if (!task) {
    complete();
    return;
  }
  current = { task, answers: {}, stage: "ready" };
  const steps = byId("steps");
  for (const step of steps.children) step.removeAttribute("aria-current");
  steps.children[task.number - 1].setAttribute("aria-current", "step");
  screen(task.label || `${session.section} · D${task.number}`, session.readyNotice(task));
  session.prepare(task);
}

function countdown(seconds, done) {
  const attempt = current;
  attempt.deadline = Date.now() + seconds * 1000;
  clock.hidden = false;
  const tick = () => {
    if (current !== attempt) return;
    const remaining = Math.max(0, Math.ceil((attempt.deadline - Date.now()) / 1000));
    clock.textContent = `${Math.floor(remaining / 60)}:${String(remaining % 60).padStart(2, "0")}`;
    if (!remaining) {
      clearInterval(interval);
      done();
    }
  };
  interval = setInterval(tick, 125);
  tick();
}

function update(id, value) {
  if (current.stage === "playing" || (current.stage === "answer" && Date.now() < current.deadline)) {
    current.answers[id] = value;
  }
}

function renderQuestion(row, id, [question, ...options], interactive = true) {
  const group = add("fieldset", row);
  add("legend", group, question);
  for (const text of options) {
    const label = add("label", group);
    if (interactive) {
      const option = add("input", label);
      option.type = "radio";
      option.name = "frage-" + id;
      option.value = text[0];
      option.checked = current.answers[id] === option.value;
      option.addEventListener("change", () => update(id, option.value));
    }
    label.append(text);
  }
}

function check(parent, id, text, className = "") {
  const label = add("label", parent, "", className);
  const option = add("input", label);
  option.type = "checkbox";
  option.checked = Boolean(current.answers[id]);
  option.addEventListener("change", () => update(id, option.checked));
  label.append(text);
  return label;
}

function interruptionButton() {
  button("Technische Störung festhalten", () => endTask("Technischer Ausfall"), true);
}

function endTask(outcome, proceed = true) {
  (session.endTask || closeTask)(outcome, proceed);
}

function answerButtons() {
  button(session.submitLabel || "Antworten abgeben", () => endTask(Date.now() >= current.deadline ? "Zeitlimit" : "Abgegeben"));
  interruptionButton();
}

function appendMarked(parent, text) {
  text.split(/\*\*(.*?)\*\*/).forEach((piece, index) => {
    if (index % 2) add("strong", parent, piece);
    else parent.append(piece);
  });
}

function renderSource(section, task) {
  add("h2", section, "Material");
  for (const part of task.source) {
    if (part.startsWith("## ")) add("h3", section, part.slice(3));
    else appendMarked(add("p", section), part);
  }
  if (task.graph) {
    const record = current;
    const image = add("img", section);
    image.alt = task.graph.alt;
    image.addEventListener("error", () => {
      if (current !== record) return;
      record.graphUnavailable = true;
      image.hidden = true;
      add("p", section, "Die Grafik konnte nicht geladen werden. Die Werte stehen in der Tabelle.", "notice");
    });
    image.src = task.graph.path || "../testdaf-digital-practice/" + task.graph.file;
  }
  if (task.table) renderTable(section, task.table);
  if (task.caption) add("p", section, task.caption, "notice");
  for (const part of task.following || []) {
    if (part.startsWith("## ")) add("h3", section, part.slice(3));
    else appendMarked(add("p", section), part);
  }
}

function renderTable(section, [headings, ...rows]) {
  const table = add("table", add("div", section, "", "table"));
  const head = add("tr", add("thead", table));
  for (const label of headings) add("th", head, label).scope = "col";
  const body = add("tbody", table);
  for (const values of rows) {
    const row = add("tr", body);
    for (const value of values) add("td", row, value);
  }
}

function closeTask(outcome, proceed = true) {
  const result = current;
  session.stopMedia?.();
  result.end ??= Date.now();
  result.outcome = outcome;
  run.results.push(result);
  current = null;
  exported = false;
  if (proceed) nextTask();
  else complete();
}

function stop() {
  if (current?.start) endTask("Abgebrochen", false);
  else complete();
}

function submitted(record) {
  return ["Zeitlimit", "Abgegeben"].includes(record.outcome);
}

function complete() {
  run.end = new Date();
  current = null;
  utility.hidden = true;
  const done = run.results.filter(submitted).length;
  screen(session.name + " beendet", `${done} von ${session.tasks.length} ${session.progressLabel || "Aufgaben abgegeben"}. ${session.completionNotice}`);
  add("p", content, "Versuchs-ID " + run.id);
  session.showResults?.(run.results);
  const label = add("label", content, session.finalNotes, "field");
  const notes = add("textarea", label, "", "short");
  notes.addEventListener("input", () => { exported = false; });
  button(session.report + " herunterladen", () => download(notes.value));
  button("Neue Übung", () => {
    if (unsavedWork() && !window.confirm("Nicht heruntergeladene Dateien dieser Übung verwerfen?")) return;
    session.reset?.(run.results);
    run = null;
    for (const step of byId("steps").children) step.removeAttribute("aria-current");
    setup();
  }, true);
  if (session.nextSection) {
    add("a", actions, session.nextSection.label).href = rehearsalLink(session.nextSection.href);
  }
  add("a", actions, "Protokolle zusammenführen").href = rehearsalLink("../testdaf-rehearsal-review/index.html");
  const planner = add("a", actions, "Lernplanung öffnen");
  planner.href = "../testdaf-study-planner/index.html";
  planner.target = "_blank";
  planner.rel = "noopener";
  session.review?.(run, session.section, () => { exported = false; });
}

function timestamp(value) {
  return value ? new Date(value).toISOString() : "–";
}

function taskKey(task) {
  return task.key || `${session.section}-D${task.number}`;
}

function download(notes = "") {
  const lines = [
    `# ${session.formName || "Digitaltraining 1"} · ${session.report}`, "",
    `- Versuchs-ID ${run.id}`,
    `- Beginn ${run.start.toISOString()}`, `- Ende ${run.end?.toISOString() || "Offener Zwischenstand"}`,
    ...(session.reportFiles?.(run.results) || []).map(name => "- Aufnahmedatei " + name),
    ...(session.describeRun?.(run) || []),
    ...session.tasks.map(task => {
      const record = run.results.find(result => result.task === task);
      const state = record?.outcome || (current?.task === task ? "Offen" : "Nicht begonnen");
      return `- Aufgabenstand · ${taskKey(task)} · ${state}`;
    }),
    "", "## Arbeitsbedingungen und Vorwissen", "", run.notes || "Keine Angaben.", "",
  ];
  for (const record of run.results) {
    lines.push(`## ${taskKey(record.task)}`, "",
      `- ${record.outcome} · Start ${timestamp(record.start)} · Ende ${timestamp(record.end)}`,
      ...session.describe(record), "");
  }
  if (current) {
    lines.push(`Aktiv beim Export · ${taskKey(current.task)}. Die aktuelle Aufgabe bleibt offen.`, "");
    if (session.describeDraft) lines.push(...session.describeDraft(current), "");
  }
  const pending = session.tasks.filter(task => !run.results.some(record => record.task === task) && current?.task !== task);
  if (pending.length) lines.push(`Noch nicht bearbeitet · ${pending.map(task => task.key || "D" + task.number).join(", ")}`, "");
  lines.push("## Beobachtete Bedingungen", "", notes || "Keine Angaben.",
    "", "Teilen Sie dieses Protokoll mit dem Coach. Ergänzen Sie vorhandene Stichpunkte und etwaige Abweichungen.");
  if (run.reviewed?.size) {
    lines.push("", "## Lösungen nach dem Abschnitt geöffnet", "");
    for (const [task, time] of run.reviewed) lines.push(`- ${task} · ${time}`);
    if ([...run.reviewed.keys()].some(task => task.startsWith("Hören-"))) {
      lines.push("- Vollständige, verständliche Wiedergabe für diese Aufgaben selbst bestätigt.");
    }
    if (run.mode === "paper") lines.push("- Erster Papierbogen für die geöffneten Aufgaben selbst bestätigt.");
  }
  lines.push(...(session.describeReview?.(run) || []));
  saveFile(new Blob([lines.join("\n") + "\n"], { type: "text/markdown;charset=utf-8" }),
    reportFilePrefix() + ".md");
  exported = Boolean(run.end);
}

function saveFile(blob, name) {
  const url = URL.createObjectURL(blob);
  const link = add("a", document.body);
  link.href = url;
  link.download = name;
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function unsavedWork() {
  return run && (!exported || session.hasUnsavedFiles?.(run.results));
}

function initDigitalSession(settings) {
  session = settings;
  const requested = new URLSearchParams(window.location.search).get("attempt");
  continuedAttempt = /^[a-f0-9]{16}$/.test(requested) ? requested : null;
  for (const task of session.tasks) add("li", byId("steps"), task.step || "D" + task.number);
  setup();
  byId("checkpoint").addEventListener("click", () => download());
  byId("stop").addEventListener("click", stop);
  window.addEventListener("beforeunload", event => {
    if (unsavedWork()) event.preventDefault();
  });
}
