"use strict";

const byId = id => document.getElementById(id);
const content = byId("content");
const actions = byId("actions");
const title = byId("phase-title");
const clock = byId("clock");
const utility = document.querySelector(".utility");
const tasks = window.LISTENING_TASKS;
let run;
let current;
let player;
let interval;
let exported = false;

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

function screen(heading, statusText = "") {
  clearInterval(interval);
  clock.hidden = true;
  title.textContent = heading;
  title.focus();
  content.replaceChildren();
  actions.replaceChildren();
  const status = add("p", content, statusText, "notice");
  status.setAttribute("role", "status");
  return status;
}

function setup() {
  screen("Hörtraining beginnen", "Sie bearbeiten die sieben Aufgaben aus Digitaltraining 1. Testen Sie Kopfhörer und Lautstärke vorab mit anderem Material.");
  const label = add("label", content, "Bekannte Aufgaben, Hilfsmittel und Einstellungen (optional)", "field");
  const notes = add("textarea", label, "", "short");
  add("p", content, "Halten Sie Papier für Stichpunkte bereit. Antworten und Zeiten bleiben bis zum Download auf dieser Seite.", "notice");
  button("Hörtraining starten", () => {
    run = { start: new Date(), notes: notes.value, results: [] };
    exported = false;
    utility.hidden = false;
    nextTask();
  });
}

function nextTask() {
  const task = tasks[run.results.length];
  if (!task) {
    complete();
    return;
  }
  current = { task, track: task.track, answers: {}, media: [], stage: "ready" };
  const steps = byId("steps");
  for (const step of steps.children) step.removeAttribute("aria-current");
  steps.children[task.number - 1].setAttribute("aria-current", "step");
  screen(`Hören · D${task.number}`,
    task.kind === "summary" ? "Machen Sie Stichpunkte. Die Zusammenfassung erscheint nach dem Hörtext." : "Beginnen Sie, wenn Sie bereit sind.");
  button("Aufgabe starten", () => startTask(task.track, task.orientation));
  if (task.audio) button("Mit Audiofassung starten", () => startTask(task.audio, task.audioOrientation), true);
}

function startTask(track, orientation) {
  current.start = Date.now();
  current.track = track;
  if (orientation) {
    playMedia(orientation, "Stimmen kennenlernen", false, beginPreview);
  } else {
    beginPreview();
  }
}

function beginPreview() {
  const task = current.task;
  if (!task.preview && task.number !== 2) {
    beginSource();
    return;
  }
  current.stage = "preview";
  screen(`D${task.number} · Vorschau`, "Lesen Sie die Aufgabe.");
  worksheet(false);
  current.previewStart = Date.now();
  const endPreview = () => {
    current.previewEnd = Date.now();
    beginSource();
  };
  if (task.preview) {
    countdown(task.preview, endPreview);
  } else {
    button("Hörtext starten", endPreview);
  }
  interruptionButton();
}

function beginSource() {
  playMedia(current.track, "Hörtext", current.task.kind !== "summary", beginAnswer);
}

function playMedia(path, label, showWorksheet, next) {
  const task = current.task;
  const status = screen(`D${task.number} · ${label}`, "Wiedergabe wird vorbereitet.");
  current.stage = "loading";
  const wrap = add("div", content, "", "media");
  const video = path.endsWith(".mp4");
  const clip = add(video ? "video" : "audio", wrap);
  if (video) {
    wrap.classList.add("under-video");
    clip.playsInline = true;
    clip.disablePictureInPicture = true;
    clip.setAttribute("aria-label", `Video zu D${task.number}`);
  } else {
    wrap.hidden = true;
  }
  clip.src = "../" + path;
  clip.preload = "auto";
  if (showWorksheet) worksheet(true);
  const inputs = content.querySelectorAll(".worksheet input, .worksheet select");
  for (const input of inputs) input.disabled = true;
  const record = { label, path, requested: Date.now() };
  current.media.push(record);
  player = clip;
  const failed = () => {
    if (player !== clip || current.stage === "failed") return;
    current.stage = "failed";
    for (const input of inputs) input.disabled = true;
    status.textContent = "Die Datei konnte nicht vollständig abgespielt werden. Halten Sie die Störung fest.";
  };
  const start = () => {
    clip.play().catch(error => {
      if (player !== clip) return;
      if (error.name === "NotAllowedError" && !record.start) {
        status.textContent = "Starten Sie die Wiedergabe über die Schaltfläche.";
        const retry = button("Wiedergabe starten", () => {
          retry.remove();
          start();
        });
        retry.focus();
      } else {
        failed();
      }
    });
  };
  clip.addEventListener("error", failed, { once: true });
  clip.addEventListener("playing", () => {
    if (player !== clip) return;
    record.start = Date.now();
    current.stage = label === "Hörtext" ? "playing" : "orientation";
    for (const input of inputs) input.disabled = false;
    status.textContent = video ? "Video läuft. Die Aufgabe bleibt sichtbar." : "Wiedergabe läuft.";
  }, { once: true });
  clip.addEventListener("ended", () => {
    if (player !== clip || !record.start || current.stage === "failed") return;
    record.end = Date.now();
    player = null;
    next();
  }, { once: true });
  interruptionButton();
  start();
}

function beginAnswer() {
  const task = current.task;
  current.stage = "answer";
  current.answerStart = Date.now();
  screen(`D${task.number} · Antworten`, "Speichern Sie Ihre erste Antwort innerhalb der angezeigten Zeit.");
  worksheet(true);
  countdown(task.answer, () => closeTask("Zeitlimit"));
  button("Antworten abgeben", () => closeTask(Date.now() >= current.deadline ? "Zeitlimit" : "Abgegeben"));
  interruptionButton();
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

function worksheet(interactive) {
  const { task } = current;
  const sheet = add("div", content, "", "worksheet");
  add("p", sheet, task.intro);
  if (task.kind === "words") {
    renderWords(sheet, task.text);
    return;
  }
  const list = add("ol", sheet);
  task.items.forEach((item, offset) => {
    const row = add("li", list);
    const id = String(offset + 1);
    if (task.kind === "multiple") {
      renderQuestion(row, id, item, interactive);
    } else if (task.kind === "summary") {
      check(row, item[0], item[0] + " · " + item[1]);
    } else if (interactive) {
      const label = add("label", row, item);
      if (task.kind === "people") {
        const select = add("select", label);
        for (const [value, caption] of [["", "Antwort wählen"], ["A", "A · Lena"], ["B", "B · Omar"], ["beide", "Beide"], ["niemand", "Niemand"]]) {
          add("option", select, caption).value = value;
        }
        select.value = current.answers[id] || "";
        select.addEventListener("change", () => update(id, select.value));
      } else {
        const editor = add("input", label);
        editor.type = "text";
        editor.spellcheck = false;
        editor.value = current.answers[id] || "";
        editor.addEventListener("input", () => update(id, editor.value));
      }
    } else {
      row.textContent = item;
    }
  });
}

function renderQuestion(row, id, [question, ...options], interactive) {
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

function renderWords(sheet, source) {
  let previousEnd = 0;
  for (const match of source.matchAll(/([^\s\[\]]+)\[(\d+)\]/g)) {
    const [marked, word, id] = match;
    sheet.append(source.slice(previousEnd, match.index));
    const label = check(sheet, id, word, "word");
    label.append(" ");
    add("small", label, id);
    previousEnd = match.index + marked.length;
  }
  sheet.append(source.slice(previousEnd));
}

function stopPlayback() {
  if (!player) return;
  const clip = player;
  player = null;
  clip.pause();
}

function interruptionButton() {
  button("Technische Störung festhalten", () => closeTask("Technischer Ausfall"), true);
}

function closeTask(outcome, proceed = true) {
  const result = current;
  stopPlayback();
  result.end = Date.now();
  result.outcome = outcome;
  run.results.push(result);
  current = null;
  exported = false;
  if (proceed) nextTask();
  else complete();
}

function stop() {
  if (current?.start) closeTask("Abgebrochen", false);
  else complete();
}

function complete() {
  run.end = new Date();
  current = null;
  utility.hidden = true;
  const done = run.results.filter(task => ["Zeitlimit", "Abgegeben"].includes(task.outcome)).length;
  screen("Hörtraining beendet", `${done} von sieben Aufgaben abgegeben. Laden Sie Ihre ersten Antworten und die Wiedergabezeiten für die Rückmeldung herunter.`);
  const label = add("label", content, "Hörbarkeit, Unterbrechungen und weitere Bedingungen (optional)", "field");
  const notes = add("textarea", label, "", "short");
  notes.addEventListener("input", () => { exported = false; });
  button("Hörprotokoll herunterladen", () => download(notes.value));
  button("Neue Übung", () => {
    if (!exported && !window.confirm("Ungespeichertes Hörprotokoll verwerfen?")) return;
    run = null;
    for (const step of byId("steps").children) step.removeAttribute("aria-current");
    setup();
  }, true);
}

function timestamp(value) {
  return value ? new Date(value).toISOString() : "–";
}

function download(notes = "") {
  const lines = [
    "# Digitaltraining 1 · Hörprotokoll", "",
    `- Beginn ${run.start.toISOString()}`, `- Ende ${run.end?.toISOString() || "Offener Zwischenstand"}`,
    "", "## Arbeitsbedingungen und Vorwissen", "", run.notes || "Keine Angaben.", "",
  ];
  for (const record of run.results) {
    const { task } = record;
    lines.push(`## Hören-D${task.number}`, "",
      `- ${record.outcome} · Start ${timestamp(record.start)} · Ende ${timestamp(record.end)}`,
      `- Antwortzeitfenster ${task.answer} s · begonnen ${timestamp(record.answerStart)}`);
    if (record.previewStart) lines.push(`- Vorschau ${timestamp(record.previewStart)} bis ${timestamp(record.previewEnd)}`);
    for (const media of record.media) lines.push(
      `- ${media.label} · ${media.path} · angefordert ${timestamp(media.requested)} · Start ${timestamp(media.start)} · Ende ${timestamp(media.end)}`);
    const final = ["Zeitlimit", "Abgegeben"].includes(record.outcome);
    if (record.answerStart || Object.keys(record.answers).length) {
      const answers = task.kind === "summary" || task.kind === "words"
        ? Object.keys(record.answers).filter(id => record.answers[id]).join(", ") || "Keine Markierung"
        : task.items.map((_, index) => `${index + 1}: ${record.answers[index + 1] || "—"}`).join(" · ");
      lines.push("", `${final ? "Erste abgegebene Antworten" : "Erfasster Arbeitsstand"} · ${answers}`);
    }
    lines.push("");
  }
  if (current) lines.push(`Aktiv beim Export · Hören-D${current.task.number}. Die aktuelle Aufgabe bleibt offen.`, "");
  const pending = tasks.filter(task => !run.results.some(record => record.task === task) && current?.task !== task);
  if (pending.length) lines.push(`Noch nicht bearbeitet · ${pending.map(task => "D" + task.number).join(", ")}`, "");
  lines.push("## Beobachtete Hörbarkeit und besondere Bedingungen", "", notes || "Keine Angaben.",
    "", "Teilen Sie dieses Protokoll mit dem Coach. Ergänzen Sie vorhandene Stichpunkte und etwaige Abweichungen.");
  const url = URL.createObjectURL(new Blob([lines.join("\n") + "\n"], { type: "text/markdown;charset=utf-8" }));
  const link = add("a", document.body);
  link.href = url;
  link.download = `digitaltraining-1-hoeren-${run.start.toISOString().replaceAll(":", "-")}.md`;
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  exported = Boolean(run.end);
}

if (tasks) {
  for (const task of tasks) add("li", byId("steps"), "D" + task.number);
  setup();
  byId("checkpoint").addEventListener("click", () => download());
  byId("stop").addEventListener("click", stop);
  window.addEventListener("beforeunload", event => {
    if (run && !exported) event.preventDefault();
  });
}
