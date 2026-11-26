"use strict";

const byId = id => document.getElementById(id);
const content = byId("content");
const actions = byId("actions");
const title = byId("phase-title");
const clock = byId("clock");
const progress = byId("steps");
const steps = Array.from(progress.children);
const sections = ["Lesen", "Hören", "Schreiben", "Sprechen"];
const sectionStarts = [reading, listening, writing, speakingSetup];
const paperHint = "Arbeiten Sie auf Papier. Datieren und beschriften Sie Ihre Arbeitsfassung.";
const mediaPath = "../";
let attempt;
let phase;
let timer;
let player;
let microphone;
let exported = false;
let plannedSetup = new URLSearchParams(window.location.search);

function element(tag, value, parent, classes) {
  const node = document.createElement(tag);
  if (value) node.textContent = value;
  if (classes) node.className = classes;
  if (parent) parent.append(node);
  return node;
}

function add(tag, parent, text = "", className = "") {
  return element(tag, text, parent, className);
}

function button(text, action, classes) {
  const node = element("button", text, actions, classes);
  node.type = "button";
  node.addEventListener("click", action);
  return node;
}

function field(parent, label, tag, choices) {
  const wrapper = element("label", label, parent, "field");
  const control = element(tag, "", wrapper);
  if (tag === "select") {
    for (const [value, caption] of choices) {
      const option = element("option", caption, control);
      option.value = value;
    }
  }
  if (tag === "input") control.type = "text";
  return control;
}

function screen(heading, section) {
  title.textContent = heading;
  content.replaceChildren();
  actions.replaceChildren();
  byId("review").replaceChildren();
  clock.hidden = true;
  for (const step of steps) step.removeAttribute("aria-current");
  if (section !== undefined) steps[section].setAttribute("aria-current", "step");
  title.focus();
}

function setup() {
  progress.hidden = false;
  screen("Kurzübung starten");
  element("p", "Wählen Sie einen Teil für eine kurze Übung. Für alle vier Teile brauchen Sie etwa 35–40 Minuten. Testen Sie für Hören und Sprechen den Ton mit einer anderen Datei. Für Sprechen können Sie das Mikrofon freigeben oder ein separates Gerät verwenden.", content);
  const grid = element("div", "", content, "setup-grid");
  const form = field(grid, "Übungsform", "select", Object.keys(MINI_FORMS).map(label => [label, "Form " + label]));
  const mode = field(grid, "Arbeitsweise", "select", [["digital", "Digital"], ["paper", "Papiernah"]]);
  const scope = field(content, "Übungsumfang", "select", [
    ["all", "Alle vier Teile"], ...sections.map((section, index) => [String(index), section]),
  ]);
  if (plannedSetup) {
    const requestedForm = plannedSetup.get("form");
    const requestedMode = plannedSetup.get("mode");
    const requestedScope = plannedSetup.get("scope");
    if (Object.hasOwn(MINI_FORMS, requestedForm)) form.value = requestedForm;
    if (["digital", "paper"].includes(requestedMode)) mode.value = requestedMode;
    if (["all", "0", "1", "2", "3"].includes(requestedScope)) scope.value = requestedScope;
    plannedSetup = null;
  }
  const notes = field(content, "Hilfsmittel, Anpassungen und bekannte Inhalte (optional)", "textarea");
  notes.className = "short";
  element("p", "Antworten und Browseraufnahmen bleiben lokal auf dieser Seite. Laden Sie beides vor dem Schließen herunter. Bewahren Sie gegebenenfalls auch Ihre Papierblätter auf.", content, "notice");
  button("Übung beginnen", () => {
    const started = new Date();
    attempt = {
      id: started.toISOString().replaceAll(":", "-").slice(0, 23) + "Z",
      start: started.toISOString(),
      form: form.value,
      mode: mode.value,
      focus: scope.value === "all" ? null : Number(scope.value),
      notes: notes.value,
      log: [],
      finished: new Set(),
      reviewed: new Map(),
    };
    const section = sections[attempt.focus];
    byId("form-label").textContent = `Form ${attempt.form} · ${mode.options[mode.selectedIndex].text}` + (section ? " · " + section : "");
    progress.hidden = Boolean(section);
    document.querySelector(".utility").hidden = false;
    sectionStarts[attempt.focus ?? 0]();
  });
}

function opened(label, section, limit) {
  phase = { label, section, start: Date.now(), limit };
  return phase;
}

function freeze(outcome, extra = {}) {
  clearInterval(timer);
  const { start, section, label, limit, answer } = phase;
  const end = limit && outcome === "Zeitlimit" ? start + limit * 1000 : Date.now();
  attempt.log.push({ start, end, section, label, limit, answer, outcome, ...extra });
  phase = null;
  exported = false;
}

function timed(label, section, seconds, render, next, initialAnswer) {
  screen(label, section);
  const record = opened(label, section, seconds);
  record.answer = initialAnswer;
  render(value => {
    if (Date.now() < record.start + seconds * 1000) record.answer = value;
  });
  function finish(requested) {
    if (phase !== record) return;
    const expired = Date.now() >= record.start + seconds * 1000;
    freeze(expired ? "Zeitlimit" : requested);
    next();
  }
  function tick() {
    const remaining = Math.max(0, seconds - Math.floor((Date.now() - record.start) / 1000));
    clock.textContent = `${Math.floor(remaining / 60)}:${String(remaining % 60).padStart(2, "0")}`;
    if (remaining === 0) finish("Zeitlimit");
  }
  button("Phase abschließen", () => finish("Abgegeben"));
  clock.hidden = false;
  timer = setInterval(tick, 125);
  tick();
}

function ready(label, section, instruction, action, caption = "Zeit starten") {
  screen(label, section);
  opened(label, section);
  element("p", instruction, content);
  button(caption, () => {
    freeze("Bereit");
    action();
  });
}

function reading() {
  ready("Lesen", 0, "Sie haben 7 Minuten. Öffnen Sie den Text erst mit dem Start der Zeit.", () => {
    const data = MINI_FORMS[attempt.form].reading;
    const answers = Array(5).fill("");
    timed("Lesen · Text und Aussagen", 0, 420, save => {
      const passage = element("div", "", content, "passage");
      for (const paragraph of data.passage.split("\n")) element("p", paragraph, passage);
      element("p", "Ordnen Sie jede Aussage als belegt, widersprochen oder offen ein.", content);
      if (attempt.mode === "paper") element("p", paperHint, content, "notice");
      const list = element("ol", "", content, "items");
      data.items.forEach((item, index) => {
        const row = element("li", "", list);
        if (attempt.mode === "paper") {
          row.textContent = item;
          return;
        }
        const control = field(row, item, "select", [
          ["", "Antwort wählen"], ["belegt", "Belegt"],
          ["widersprochen", "Widersprochen"], ["offen", "Offen"],
        ]);
        control.addEventListener("change", () => {
          answers[index] = control.value;
          save(answers.slice());
        });
      });
    }, () => transfer("Lesen", 0), attempt.mode === "digital" ? answers.slice() : undefined);
  });
}

function advance(section, finished = true) {
  if (finished) attempt.finished.add(section);
  if (attempt.focus !== null || section === sections.length - 1) complete();
  else sectionStarts[section + 1]();
}

function transfer(label, section) {
  if (attempt.mode === "digital") {
    advance(section);
    return;
  }
  ready(`${label} · Übertragen`, section, "Halten Sie Ihre Arbeitsfassung fest. In der nächsten Minute übertragen Sie die endgültigen Antworten auf ein separates nummeriertes Blatt.", () => {
    timed(`${label} · Antwortblatt`, section, 60, () => {
      element("p", "Übertragen Sie jetzt Ihre Antworten. Beschriften Sie das Blatt als endgültige Fassung und bewahren Sie beide Fassungen auf.", content);
    }, () => advance(section));
  });
}

function audioStage(label, section, file, plays, instruction, next, failure) {
  screen(label, section);
  const record = opened(label, section);
  record.track = file;
  record.playStarts = [];
  record.ends = [];
  element("p", instruction, content);
  const status = element("p", "Wiedergabe bereit.", content, "notice");
  status.setAttribute("role", "status");
  const play = button("Audio abspielen", () => {
    play.disabled = true;
    const clip = new Audio(mediaPath + file);
    player = clip;
    const failed = () => {
      if (phase !== record || player !== clip) return;
      player = null;
      status.textContent = "Die Datei konnte nicht vollständig abgespielt werden. Halten Sie den technischen Ausfall fest.";
    };
    clip.addEventListener("error", failed, { once: true });
    clip.addEventListener("playing", () => {
      if (phase !== record || player !== clip) return;
      record.playStarts.push(Date.now());
      status.textContent = `Wiedergabe ${record.ends.length + 1} von ${plays} läuft.`;
    }, { once: true });
    clip.addEventListener("ended", () => {
      if (phase !== record || player !== clip) return;
      player = null;
      record.ends.push(Date.now());
      if (record.ends.length < plays) {
        play.textContent = "Zweite Wiedergabe starten";
        play.disabled = false;
        status.textContent = "Erste Wiedergabe beendet. Halten Sie Ihre ersten Stichpunkte fest.";
      } else {
        play.hidden = true;
        status.textContent = `Vollständig abgespielt: ${record.ends.length} von ${plays}.`;
        const proceed = button("Weiter", () => {
          freeze("Wiedergabe beendet", mediaEvidence(record));
          next();
        });
        proceed.focus();
      }
    }, { once: true });
    clip.play().catch(failed);
  });
  button("Technischen Ausfall festhalten", () => {
    stopPlayback();
    freeze("Technischer Ausfall", mediaEvidence(record));
    failure();
  }, "quiet");
}

function mediaEvidence(record) {
  return { track: record.track, playStarts: record.playStarts, playEnds: record.ends };
}

function stopPlayback() {
  const clip = player;
  player = null;
  if (clip) clip.pause();
}

function listening() {
  const data = MINI_FORMS[attempt.form].listening;
  const paper = attempt.mode === "paper";
  audioStage("Hören · Beitrag", 1, data.track, paper ? 2 : 1,
    "Hören Sie den Beitrag und machen Sie Stichpunkte. Öffnen Sie die Aussagen erst nach der vorgesehenen Wiedergabe.",
    () => {
      const selected = new Set();
      timed("Hören · Aussagen", 1, 150, save => {
        element("p", "Markieren Sie die zwei inhaltlich falschen Aussagen.", content);
        if (paper) element("p", paperHint, content, "notice");
        const list = element("ol", "", content, "items");
        data.items.forEach((item, index) => {
          const row = element("li", "", list);
          if (paper) {
            row.textContent = item;
            return;
          }
          const label = element("label", "", row, "check");
          const box = element("input", "", label);
          box.type = "checkbox";
          element("span", item, label);
          box.addEventListener("change", () => {
            if (box.checked) selected.add(index + 1);
            else selected.delete(index + 1);
            save(Array.from(selected).sort((left, right) => left - right));
          });
        });
      }, () => transfer("Hören", 1), paper ? undefined : []);
    }, () => advance(1, false));
}

function renderWritingMaterial(parent, data, mode) {
  element("p", data.Material, parent);
  const table = element("table", "", element("div", "", parent, "table"));
  const head = element("tr", "", element("thead", "", table));
  for (const value of data.table[0]) element("th", value, head).scope = "col";
  const body = element("tbody", "", table);
  for (const entries of data.table.slice(1)) {
    const row = element("tr", "", body);
    for (const value of entries) element("td", value, row);
  }
  element("p", mode === "digital" ? data.Digital : data.Papiernah, parent);
}

function writing() {
  ready("Schreiben", 2, "Sie haben 15 Minuten. Lesen Sie die Aufgabe und vergleichen Sie die Angaben im Text und in der Tabelle.", () => {
    const data = MINI_FORMS[attempt.form].writing;
    const digital = attempt.mode === "digital";
    timed("Schreiben · Aufgabe", 2, 900, save => {
      renderWritingMaterial(content, data, attempt.mode);
      if (digital) {
        const text = field(content, "Ihre erste Fassung", "textarea");
        text.spellcheck = false;
        text.setAttribute("autocorrect", "off");
        text.addEventListener("input", () => save(text.value));
      } else {
        element("p", "Schreiben Sie von Hand. Bewahren Sie den Text auf und fotografieren Sie das Blatt nach der Übung.", content, "notice");
      }
    }, () => advance(2), digital ? "" : undefined);
  });
}

function speakingSetup() {
  screen("Sprechen · Aufnahme einrichten", 3);
  const record = opened("Sprechen · Aufnahme einrichten", 3);
  const status = element("p", "", content, "notice");
  status.setAttribute("role", "status");
  if (SpeakingCapture.available) {
    status.textContent = "Mit Ihrer Freigabe bleibt das Mikrofon bis zum Ende des Sprechteils verbunden. Die Aufnahme startet erst nach dem Sprechsignal, wenn Sie die Antwortzeit starten.";
    const connect = button("Mikrofon freigeben", async () => {
      connect.disabled = true;
      status.textContent = "Warten auf die Mikrofonfreigabe. Sie können auch ein separates Gerät verwenden.";
      try {
        const selected = await SpeakingCapture.connect();
        if (phase !== record) {
          selected.release();
          return;
        }
        microphone = selected;
        attempt.captureMethod = "Browser";
        freeze("Mikrofon verbunden");
        speaking();
      } catch {
        if (phase !== record) return;
        attempt.captureNote = "Die Mikrofonverbindung konnte nicht hergestellt werden.";
        status.textContent = attempt.captureNote + " Prüfen Sie die Berechtigung oder verwenden Sie ein separates Gerät.";
        connect.disabled = false;
      }
    });
  } else {
    attempt.captureNote = "Browseraufnahme in dieser Umgebung nicht verfügbar.";
    status.textContent = attempt.captureNote + " Verwenden Sie ein separates Gerät.";
  }
  button("Separates Aufnahmegerät verwenden", () => {
    attempt.captureMethod = "Separates Gerät";
    freeze("Externes Gerät gewählt");
    speaking();
  }, "quiet");
}

function speaking() {
  const data = MINI_FORMS[attempt.form].speaking;
  audioStage("Sprechen · Beitrag", 3, data.track, 1,
    `${data.context} Hören Sie den Beitrag und halten Sie die Kernpunkte in Stichworten fest.`,
    () => {
      timed("Sprechen · Vorbereitung", 3, 75, () => {
        element("p", "Bereiten Sie Ihre Antwort vor. Verwenden Sie Ihre Stichpunkte. Halten Sie Ihr Aufnahmegerät bereit.", content);
      }, () => audioStage("Sprechen · Signal", 3, data.cue, 1,
        "Spielen Sie das Signal ab. Starten Sie anschließend die Aufnahme und die Antwortzeit.",
        responseRecording, complete));
    }, complete);
}

function responseRecording() {
  if (!microphone) {
    ready("Sprechen · Aufnahme bereit?", 3,
      "Starten Sie Ihr separates Aufnahmegerät. Beginnen Sie unmittelbar danach die Antwortzeit und sprechen Sie bis zu 90 Sekunden.",
      responseTime, "Antwortzeit starten");
    return;
  }
  screen("Sprechen · Aufnahme bereit?", 3);
  opened("Sprechen · Aufnahme bereit?", 3);
  const status = element("p", "Starten Sie die Aufnahme und sprechen Sie bis zu 90 Sekunden.", content);
  status.setAttribute("role", "status");
  const start = button("Aufnahme und Antwortzeit starten", () => {
    try {
      microphone.start(() => {
        if (phase?.label === "Sprechen · Antwortzeit") {
          freeze("Technischer Ausfall");
          complete();
        }
      });
    } catch {
      attempt.captureNote = "Die Browseraufnahme konnte nicht starten.";
      status.textContent = attempt.captureNote + " Starten Sie Ihr separates Aufnahmegerät und wählen Sie es unten.";
      microphone.release();
      microphone = null;
      start.disabled = true;
      return;
    }
    freeze("Bereit");
    responseTime();
  });
  button("Separates Gerät ist bereit", () => {
    microphone?.release();
    microphone = null;
    attempt.captureMethod = "Separates Gerät";
    freeze("Externes Gerät gewählt");
    responseTime();
  }, "quiet");
}

function responseTime() {
  timed("Sprechen · Antwortzeit", 3, 90, () => {
    const instruction = microphone
      ? "Aufnahme läuft. Sprechen Sie jetzt. Bei Ablauf der Zeit endet die Aufnahme automatisch."
      : "Sprechen Sie jetzt. Speichern Sie die erste Aufnahme nach Ablauf der Zeit oder wenn Sie früher fertig sind.";
    element("p", instruction, content);
  }, () => advance(3));
}

async function complete() {
  attempt.end = new Date().toISOString();
  document.querySelector(".utility").hidden = true;
  if (microphone) {
    const selected = microphone;
    microphone = null;
    if (selected.startedAt) {
      screen("Aufnahme wird gespeichert", 3);
      attempt.recording = await selected.finish();
      attempt.recording.partial = attempt.recording.interrupted || !attempt.finished.has(3);
      if (attempt.recording.partial || !attempt.recording.blob.size) attempt.finished.delete(3);
    } else {
      selected.release();
    }
  }
  screen("Übung beendet");
  const interrupted = attempt.log.some(item => ["Technischer Ausfall", "Abgebrochen"].includes(item.outcome));
  element("p", interrupted
    ? "Ihr Protokoll enthält die bearbeiteten Phasen und die erfassten Unterbrechungen."
    : "Laden Sie Ihre ersten Antworten und Zeiten als Protokoll herunter.", content);
  const recording = attempt.recording;
  if (recording?.blob.size) {
    const message = element("p", recording.partial
      ? "Eine Teilaufnahme ist verfügbar. Prüfen Sie die Datei und beschreiben Sie die Unterbrechung."
      : "Ihre erste Sprechaufnahme ist verfügbar. Spielen Sie sie ab, um die Verständlichkeit zu prüfen.", content);
    message.className = "notice";
    const preview = element("audio", "", content);
    preview.controls = true;
    preview.preload = "metadata";
    preview.setAttribute("aria-label", "Sprechaufnahme abspielen");
    recording.previewUrl = URL.createObjectURL(recording.blob);
    preview.src = recording.previewUrl;
    button("Sprechaufnahme herunterladen", () => {
      saveFile(recording.blob, recordingName(recording));
      recording.downloaded = true;
    }, "quiet");
  } else if (attempt.captureMethod === "Browser" && attempt.log.some(item => item.label === "Sprechen · Antwortzeit")) {
    element("p", "Für diese Antwort ist keine Audiodatei verfügbar.", content, "notice");
  }
  element("h2", "Für die Rückmeldung", content);
  const attachments = reviewAttachments();
  if (attachments.length) {
    const list = element("ul", "", content);
    for (const attachment of attachments) element("li", attachment, list);
  }
  const capture = field(content, "Dateien und tatsächliche Bedingungen (optional)", "textarea");
  capture.placeholder = "Name der Aufnahme, Papierblätter, Hörbarkeit, Pausen oder Nachträge";
  capture.addEventListener("input", () => { exported = false; });
  const feedbackScope = sections[attempt.focus] ?? "allen vier Teilen";
  element("p", `Teilen Sie das Protokoll und die vorhandenen Originaldateien für eine Rückmeldung zu ${feedbackScope}.`, content, "notice");
  MiniReceptiveReview.render(byId("review"), attempt, MINI_FORMS[attempt.form], () => { exported = false; });
  MiniProductiveReview.render(byId("review"), attempt, MINI_FORMS[attempt.form], () => { exported = false; });
  button("Protokoll herunterladen", () => download(capture.value));
  button("Neue Übung", () => {
    if (unsavedWork() && !window.confirm("Nicht heruntergeladene Dateien dieser Übung verwerfen?")) return;
    for (const audio of document.querySelectorAll("#content audio, #review audio")) audio.pause();
    if (recording?.previewUrl) {
      URL.revokeObjectURL(recording.previewUrl);
    }
    attempt = null;
    byId("form-label").textContent = "";
    setup();
  }, "quiet");
  const planner = element("a", "Lernplanung öffnen", actions);
  planner.href = "../testdaf-study-planner/index.html";
  planner.target = "_blank";
  planner.rel = "noopener";
}

function formatTime(value) {
  return new Date(value).toISOString();
}

function recordingName(recording) {
  return `testdaf-kurztraining-${attempt.form}-${attempt.id}-sprechen.${SpeakingCapture.extension(recording.blob)}`;
}

function unsavedWork() {
  const recording = attempt?.recording;
  return attempt && (!exported || (recording?.blob.size && !recording.downloaded));
}

function reviewAttachments() {
  const sawTask = label => attempt.log.some(item => item.label === label);
  const attachments = [];
  if (attempt.mode === "paper") {
    for (const [section, label] of [["Lesen", "Text und Aussagen"], ["Hören", "Aussagen"]]) {
      if (!sawTask(`${section} · ${label}`)) continue;
      const finalSheet = sawTask(`${section} · Antwortblatt`) ? " und vorhandenes endgültiges Antwortblatt" : "";
      attachments.push(`${section} · Arbeitsblatt${finalSheet}`);
    }
    if (!sawTask("Hören · Aussagen") && attempt.log.some(item => item.label === "Hören · Beitrag" && item.playStarts?.length)) {
      attachments.push("Hören · Stichpunkte zur gehörten Passage, falls vorhanden");
    }
    if (sawTask("Schreiben · Aufgabe")) attachments.push("Schreiben · erste handschriftliche Fassung");
  }
  const recording = attempt.recording;
  if (recording?.blob.size) {
    attachments.push(`Sprechen · ${recording.partial ? "Teilaufnahme" : "Originalaufnahme"} ${recordingName(recording)}`);
  } else if (attempt.captureMethod === "Separates Gerät" && sawTask("Sprechen · Antwortzeit")) {
    attachments.push("Sprechen · Originaldatei vom separaten Gerät, falls vorhanden");
  }
  return attachments;
}

function download(attachments = "") {
  const mode = attempt.mode === "paper" ? "Papiernah" : "Digital";
  const completed = attempt.end ?? "Offen – Zwischenstand";
  const focus = sections[attempt.focus];
  const report = [
    "# TestDaF Kurztraining · Protokoll", "",
    `- Versuchs-ID ${attempt.id}`,
    `- Original-Kurzübung ${attempt.form} · ${mode}`,
    `- Übungsumfang ${focus ?? "Alle vier Teile"}`,
    `- Material-ID ${MINI_FORMS[attempt.form].materialId}`,
    `- Beginn ${attempt.start}`, `- Ende ${completed}`, "",
    "## Hilfsmittel, Anpassungen und Vorwissen", "", attempt.notes || "Keine Angaben.", "",
    "## Phasenübersicht", "",
  ];
  sections.forEach((section, index) => {
    let status = attempt.focus === null || attempt.focus === index ? "Nicht begonnen" : "Nicht gewählt";
    if (attempt.finished.has(index)) status = "Phasen abgeschlossen";
    else if (attempt.log.some(item => item.section === index) || phase?.section === index) status = "Nicht vollständig";
    report.push(`- ${section} · ${status}`);
  });
  report.push("");
  for (const item of attempt.log) {
    report.push(`## ${item.label}`, "",
      `- Beginn ${formatTime(item.start)} · Ende ${formatTime(item.end)}`,
      `- Dauer ${((item.end - item.start) / 1000).toFixed(1)} s · ${item.outcome}`);
    if (item.limit) report.push(`- Zeitfenster ${item.limit} s`);
    if (item.track) report.push(`- Datei ${item.track} · ${item.playEnds.length} vollständige Wiedergabe(n)`,
      `- Start ${item.playStarts.map(formatTime).join(", ") || "–"} · Ende ${item.playEnds.map(formatTime).join(", ") || "–"}`);
    if (Array.isArray(item.answer)) {
      const labels = item.section === 0 ? item.answer.map((answer, index) => `${index + 1}. ${answer || "—"}`) : item.answer;
      report.push("", labels.join(" · ") || "Keine Markierung.");
    } else if (typeof item.answer === "string") {
      const fenceLength = Array.from(item.answer.matchAll(/~+/g)).reduce(
        (length, match) => Math.max(length, match[0].length + 1), 3
      );
      const fence = "~".repeat(fenceLength);
      report.push("", fence, item.answer, fence);
    }
    report.push("");
  }
  if (phase) report.push(`- Aktuelle Phase beim Export: ${phase.label} (noch offen).`, "");
  const recording = attempt.recording;
  if (attempt.captureMethod) {
    report.push("## Sprechaufnahme", "", `- Methode ${attempt.captureMethod}`);
    if (attempt.captureNote) report.push(`- ${attempt.captureNote}`);
    if (recording) {
      if (recording.blob.size) {
        report.push(`- ${recording.partial ? "Teilaufnahme" : "Browseraufnahme"} ${recordingName(recording)}`);
      } else {
        report.push("- Keine Audiodatei erfasst.");
      }
      report.push(`- Aufnahmebeginn ${formatTime(recording.startedAt)} · Stopp angefordert ${formatTime(recording.stopRequested)}`);
    } else if (attempt.captureMethod === "Separates Gerät") {
      report.push("- Eine vorhandene Aufnahme vom separaten Gerät bitte beifügen.");
    } else {
      report.push(attempt.end ? "- Keine Antwortaufnahme gestartet." : "- Browseraufnahme noch nicht abgeschlossen.");
    }
    report.push("");
  }
  report.push("## Dateien und tatsächliche Bedingungen", "",
    "Aufnahmen und Papierblätter liegen separat. Wiedergabezeiten stammen vom Player.", "",
    attachments || "Keine Angaben.");
  if (attempt.reviewed.size) {
    report.push("", "## Lösungen nach dem Versuch geöffnet", "");
    for (const [section, time] of attempt.reviewed) report.push(`- ${section} · ${time}`);
    if (attempt.reviewed.has("Hören")) report.push("- Hörtext vollständig und verständlich laut eigener Bestätigung.");
    if (attempt.mode === "paper" && (attempt.reviewed.has("Lesen") || attempt.reviewed.has("Hören"))) {
      report.push("- Erstes endgültiges Papier-Antwortblatt für die geöffneten rezeptiven Abschnitte selbst bestätigt.");
    }
  }
  report.push(...MiniProductiveReview.describe(attempt));
  if (attempt.end) {
    report.push("", "## Für die Rückmeldung", "",
      focus
        ? `Bitte besprich meinen ersten Versuch in ${focus}. Nenne einen belegten Befund oder den fehlenden Beleg und einen nächsten Schritt. Halte die übrigen Aufgaben und Lösungen zurück.`
        : "Bitte besprich meinen ersten Versuch in Lesen, Hören, Schreiben und Sprechen. Benenne pro Teil einen belegten Befund oder den fehlenden Beleg und jeweils einen nächsten Schritt. Wähle die wichtigste Übung für meine verfügbare Lernzeit. Halte die Lösungen einer noch ungesehenen Folgeform für den nächsten Versuch zurück.");
    const evidence = reviewAttachments();
    if (evidence.length) report.push("", ...evidence.map(item => `- ${item}`));
  }
  saveFile(new Blob([report.join("\n") + "\n"], { type: "text/markdown;charset=utf-8" }),
    `testdaf-kurztraining-${attempt.form}-${attempt.id}.md`);
  exported = Boolean(attempt.end);
}

function saveFile(blob, name) {
  const url = URL.createObjectURL(blob);
  const link = element("a", "", document.body);
  link.href = url;
  link.download = name;
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

if (window.MINI_FORMS) {
  setup();
  byId("checkpoint").addEventListener("click", () => download());
  byId("stop").addEventListener("click", () => {
    if (!phase) return;
    stopPlayback();
    freeze("Abgebrochen", phase.track ? mediaEvidence(phase) : {});
    complete();
  });
  window.addEventListener("beforeunload", event => {
    if (unsavedWork()) event.preventDefault();
  });
  window.addEventListener("pagehide", () => microphone?.release());
}
