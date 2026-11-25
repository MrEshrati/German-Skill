"use strict";

function startTask(track, orientation) {
  current.start = Date.now();
  current.track = track;
  current.media = [];
  if (orientation) {
    playPracticeMedia(orientation, "Stimmen kennenlernen", null, beginPreview);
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
  const render = current.task.kind === "summary" ? null : () => worksheet(true);
  playPracticeMedia(current.track, "Hörtext", render, beginAnswer);
}

function beginAnswer() {
  const task = current.task;
  current.stage = "answer";
  current.answerStart = Date.now();
  screen(`D${task.number} · Antworten`, "Speichern Sie Ihre erste Antwort innerhalb der angezeigten Zeit.");
  worksheet(true);
  countdown(task.answer, () => closeTask("Zeitlimit"));
  answerButtons();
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

function describeListening(record) {
  const { task } = record;
  const lines = [`- Antwortzeitfenster ${task.answer} s · begonnen ${timestamp(record.answerStart)}`];
  if (record.previewStart) lines.push(`- Vorschau ${timestamp(record.previewStart)} bis ${timestamp(record.previewEnd)}`);
  for (const media of record.media) lines.push(
    `- ${media.label} · ${media.path} · angefordert ${timestamp(media.requested)} · Start ${timestamp(media.start)} · Ende ${timestamp(media.end)}`);
  if (record.answerStart || Object.keys(record.answers).length) {
    const answers = task.kind === "summary" || task.kind === "words"
      ? Object.keys(record.answers).filter(id => record.answers[id]).join(", ") || "Keine Markierung"
      : task.items.map((_, index) => `${index + 1}: ${record.answers[index + 1] || "—"}`).join(" · ");
    lines.push("", `${submitted(record) ? "Erste abgegebene Antworten" : "Erfasster Arbeitsstand"} · ${answers}`);
  }
  return lines;
}

if (window.LISTENING_TASKS) {
  initDigitalSession({
    tasks: window.LISTENING_TASKS,
    section: "Hören",
    name: "Hörtraining",
    report: "Hörprotokoll",
    slug: "hoeren",
    intro: "Sie bearbeiten die sieben Aufgaben aus Digitaltraining 1. Testen Sie Kopfhörer und Lautstärke vorab mit anderem Material.",
    storageNotice: "Halten Sie Papier für Stichpunkte bereit. Antworten und Zeiten bleiben bis zum Download auf dieser Seite.",
    readyNotice: task => task.kind === "summary"
      ? "Machen Sie Stichpunkte. Die Zusammenfassung erscheint nach dem Hörtext."
      : "Beginnen Sie, wenn Sie bereit sind.",
    prepare(task) {
      button("Aufgabe starten", () => startTask(task.track, task.orientation));
      if (task.audio) button("Mit Audiofassung starten", () => startTask(task.audio, task.audioOrientation), true);
    },
    stopMedia: stopPlayback,
    describe: describeListening,
    review: DigitalReceptiveReview.render,
    completionNotice: "Laden Sie Ihre ersten Antworten und die Wiedergabezeiten für die Rückmeldung herunter.",
    finalNotes: "Hörbarkeit, Unterbrechungen und weitere Bedingungen (optional)",
    nextSection: { label: "Weiter zum Schreibtraining", href: "../testdaf-digital-writing-run/index.html" },
  });
}
