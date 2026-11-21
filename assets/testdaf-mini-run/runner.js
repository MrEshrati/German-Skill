"use strict";

const byId = id => document.getElementById(id);
const content = byId("content");
const actions = byId("actions");
const title = byId("phase-title");
const clock = byId("clock");
const steps = Array.from(document.querySelectorAll(".steps li"));
const sections = ["Lesen", "Hören", "Schreiben", "Sprechen"];
const paperHint = "Arbeiten Sie auf Papier. Datieren und beschriften Sie Ihre Arbeitsfassung.";
const mediaPath = "../";
let attempt;
let phase;
let timer;
let player;
let exported = false;

function element(tag, value, parent, classes) {
  const node = document.createElement(tag);
  if (value) node.textContent = value;
  if (classes) node.className = classes;
  if (parent) parent.append(node);
  return node;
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
  clock.hidden = true;
  for (const step of steps) step.removeAttribute("aria-current");
  if (section !== undefined) steps[section].setAttribute("aria-current", "step");
  title.focus();
}

function setup() {
  screen("Kurzübung starten");
  element("p", "Üben Sie Lesen, Hören, Schreiben und Sprechen in etwa 35–40 Minuten. Bereiten Sie Kopfhörer und ein separates Aufnahmegerät vor. Testen Sie den Ton mit einer beliebigen anderen Datei.", content);
  const grid = element("div", "", content, "setup-grid");
  const form = field(grid, "Übungsform", "select", [["A", "Form A"], ["B", "Form B"]]);
  const mode = field(grid, "Arbeitsweise", "select", [["digital", "Digital"], ["paper", "Papiernah"]]);
  const notes = field(content, "Hilfsmittel, Anpassungen und bekannte Inhalte (optional)", "textarea");
  notes.className = "short";
  element("p", "Die Übung speichert im Browser nur bis zum Schließen der Seite. Laden Sie die Antworten am Ende herunter. Papierblätter und Sprachaufnahmen speichern Sie separat.", content, "notice");
  button("Übung beginnen", () => {
    const started = new Date();
    attempt = {
      id: started.toISOString().replaceAll(":", "-").slice(0, 23) + "Z",
      start: started.toISOString(),
      form: form.value,
      mode: mode.value,
      notes: notes.value,
      log: [],
      finished: new Set(),
    };
    byId("form-label").textContent = `Form ${attempt.form} · ${mode.options[mode.selectedIndex].text}`;
    document.querySelector(".utility").hidden = false;
    reading();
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
    }, () => transfer("Lesen", 0, listening), attempt.mode === "digital" ? answers.slice() : undefined);
  });
}

function transfer(label, section, next) {
  const sectionFinished = () => {
    attempt.finished.add(section);
    next();
  };
  if (attempt.mode === "digital") {
    sectionFinished();
    return;
  }
  ready(`${label} · Übertragen`, section, "Halten Sie Ihre Arbeitsfassung fest. In der nächsten Minute übertragen Sie die endgültigen Antworten auf ein separates nummeriertes Blatt.", () => {
    timed(`${label} · Antwortblatt`, section, 60, () => {
      element("p", "Übertragen Sie jetzt Ihre Antworten. Beschriften Sie das Blatt als endgültige Fassung und bewahren Sie beide Fassungen auf.", content);
    }, sectionFinished);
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
      }, () => transfer("Hören", 1, writing), paper ? undefined : []);
    }, writing);
}

function writing() {
  ready("Schreiben", 2, "Sie haben 15 Minuten. Lesen Sie die Aufgabe und vergleichen Sie die Angaben im Text und in der Tabelle.", () => {
    const data = MINI_FORMS[attempt.form].writing;
    const digital = attempt.mode === "digital";
    timed("Schreiben · Aufgabe", 2, 900, save => {
      element("p", data.Material, content);
      const table = element("table", "", element("div", "", content, "table"));
      const head = element("tr", "", element("thead", "", table));
      for (const value of data.table[0]) element("th", value, head).scope = "col";
      const body = element("tbody", "", table);
      for (const entries of data.table.slice(1)) {
        const row = element("tr", "", body);
        for (const value of entries) element("td", value, row);
      }
      element("p", digital ? data.Digital : data.Papiernah, content);
      if (digital) {
        const text = field(content, "Ihre erste Fassung", "textarea");
        text.spellcheck = false;
        text.setAttribute("autocorrect", "off");
        text.addEventListener("input", () => save(text.value));
      } else {
        element("p", "Schreiben Sie von Hand. Bewahren Sie den Text auf und fotografieren Sie das Blatt nach der Übung.", content, "notice");
      }
    }, () => {
      attempt.finished.add(2);
      speaking();
    }, digital ? "" : undefined);
  });
}

function speaking() {
  const data = MINI_FORMS[attempt.form].speaking;
  audioStage("Sprechen · Beitrag", 3, data.track, 1,
    `${data.context} Hören Sie den Beitrag und halten Sie die Kernpunkte in Stichworten fest.`,
    () => {
      timed("Sprechen · Vorbereitung", 3, 75, () => {
        element("p", "Bereiten Sie Ihre Antwort vor. Verwenden Sie Ihre Stichpunkte. Halten Sie Ihr Aufnahmegerät bereit.", content);
      }, () => audioStage("Sprechen · Signal", 3, data.cue, 1,
        "Spielen Sie das Signal ab. Starten Sie anschließend Ihre lokale Aufnahme und die Antwortzeit.",
        responseRecording, complete));
    }, complete);
}

function responseRecording() {
  ready("Sprechen · Aufnahme bereit?", 3,
    "Starten Sie Ihre Aufnahme. Beginnen Sie unmittelbar danach die Antwortzeit und sprechen Sie bis zu 90 Sekunden.",
    () => timed("Sprechen · Antwortzeit", 3, 90, () => {
      element("p", "Sprechen Sie jetzt. Speichern Sie die erste Aufnahme nach Ablauf der Zeit oder wenn Sie früher fertig sind.", content);
    }, () => {
      attempt.finished.add(3);
      complete();
    }), "Antwortzeit starten");
}

function complete() {
  attempt.end = new Date().toISOString();
  screen("Übung beendet");
  document.querySelector(".utility").hidden = true;
  const interrupted = attempt.log.some(item => ["Technischer Ausfall", "Abgebrochen"].includes(item.outcome));
  element("p", interrupted
    ? "Ihr Protokoll enthält die bearbeiteten Phasen und die erfassten Unterbrechungen."
    : "Laden Sie Ihre ersten Antworten und Zeiten als Protokoll herunter.", content);
  const capture = field(content, "Dateien und tatsächliche Bedingungen (optional)", "textarea");
  capture.placeholder = "Name der Aufnahme, Papierblätter, Hörbarkeit, Pausen oder Nachträge";
  capture.addEventListener("input", () => { exported = false; });
  element("p", "Fügen Sie Ihre ursprüngliche Sprachaufnahme und gegebenenfalls die Papierblätter beim Teilen separat bei.", content, "notice");
  button("Protokoll herunterladen", () => download(capture.value));
  button("Neue Übung", () => {
    if (!exported && !window.confirm("Ungespeichertes Protokoll verwerfen?")) return;
    attempt = null;
    byId("form-label").textContent = "";
    setup();
  }, "quiet");
}

function formatTime(value) {
  return new Date(value).toISOString();
}

function download(attachments = "") {
  const mode = attempt.mode === "paper" ? "Papiernah" : "Digital";
  const completed = attempt.end ?? "Offen – Zwischenstand";
  const report = [
    "# TestDaF Kurztraining · Protokoll", "",
    `- Versuchs-ID ${attempt.id}`,
    `- Original-Kurzübung ${attempt.form} · ${mode}`,
    `- Beginn ${attempt.start}`, `- Ende ${completed}`, "",
    "## Hilfsmittel, Anpassungen und Vorwissen", "", attempt.notes || "Keine Angaben.", "",
    "## Phasenübersicht", "",
  ];
  sections.forEach((section, index) => {
    let status = "Nicht begonnen";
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
  report.push("## Dateien und tatsächliche Bedingungen", "",
    "Aufnahmen und Papierblätter liegen separat. Wiedergabezeiten stammen vom Player.", "",
    attachments || "Keine Angaben.");
  const url = URL.createObjectURL(new Blob([report.join("\n") + "\n"], { type: "text/markdown;charset=utf-8" }));
  const link = element("a", "", document.body);
  link.href = url;
  link.download = `testdaf-kurztraining-${attempt.form}-${attempt.id}.md`;
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  exported = Boolean(attempt.end);
}

if (window.MINI_FORMS) {
  setup();
  byId("checkpoint").addEventListener("click", () => download());
  byId("stop").addEventListener("click", () => {
    if (!window.confirm("Übung jetzt beenden und bisherige Antworten festhalten?")) return;
    stopPlayback();
    freeze("Abgebrochen", phase.track ? mediaEvidence(phase) : {});
    complete();
  });
  window.addEventListener("beforeunload", event => {
    if (attempt && !exported) event.preventDefault();
  });
}
