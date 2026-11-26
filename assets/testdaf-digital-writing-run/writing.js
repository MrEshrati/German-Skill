"use strict";

function prepareWriting(task) {
  button("Aufgabe starten", () => {
    screen(`D${task.number} · Bearbeiten`, "Ihre erste Fassung wird bei der Abgabe oder am Zeitlimit festgehalten.");
    current.start = Date.now();
    current.stage = "answer";
    appendMarked(add("p", content), task.guidance);
    const grid = add("div", content, "", "writing-grid");
    const source = add("section", grid, "", "writing-source");
    source.tabIndex = 0;
    source.setAttribute("aria-label", "Aufgabenmaterial");
    renderSource(source, task);
    renderEditor(add("section", grid, "", "writing-editor"));
    countdown(task.duration, () => closeTask("Zeitlimit"));
    answerButtons();
  });
}

function wordCount(text) {
  return (text.match(/[\p{L}\p{N}][\p{L}\p{M}\p{N}]*(?:[-’'][\p{L}\p{N}][\p{L}\p{M}\p{N}]*)*/gu) || []).length;
}

function renderEditor(section) {
  const label = add("label", section);
  add("strong", label, "Ihre erste Fassung");
  const editor = add("textarea", label);
  editor.spellcheck = false;
  editor.autocomplete = "off";
  editor.setAttribute("autocorrect", "off");
  editor.setAttribute("autocapitalize", "off");
  const count = add("output", section, "0 Wörter (ungefähr)");
  count.setAttribute("aria-live", "off");
  editor.addEventListener("input", () => {
    update("text", editor.value);
    count.textContent = `${wordCount(current.answers.text || "")} Wörter (ungefähr)`;
  });
}

function draftBlock(record, heading) {
  const text = record.answers.text || "";
  let fenceLength = 3;
  for (const match of text.matchAll(/~+/g)) fenceLength = Math.max(fenceLength, match[0].length + 1);
  const fence = "~".repeat(fenceLength);
  return [heading, "", `- Ungefähre Wortzahl ${wordCount(text)}`, "", fence, text, fence];
}

function describeWriting(record) {
  const lines = [`- Zeitfenster ${record.task.duration} s`];
  if (record.graphUnavailable) lines.push("- Grafik nicht geladen. Die Datentabelle war verfügbar.");
  const heading = submitted(record) ? "### Erste abgegebene Fassung" : "### Erfasster Arbeitsstand";
  return [...lines, "", ...draftBlock(record, heading)];
}

if (window.WRITING_TASKS) {
  const tasks = window.WRITING_TASKS;
  const minutes = tasks.reduce((total, task) => total + task.duration, 0) / 60;
  initDigitalSession({
    tasks,
    section: "Schreiben",
    name: "Schreibtraining",
    report: "Schreibprotokoll",
    slug: "schreiben",
    intro: `Sie bearbeiten die Argumentation und die Zusammenfassung aus Digitaltraining 1. Die Aufgabenzeit beträgt insgesamt ${minutes} Minuten.`,
    storageNotice: "Laden Sie vor dem Schließen das Schreibprotokoll herunter. Den offenen Entwurf können Sie als Zwischenstand sichern.",
    readyNotice: task => `Sie haben ${task.duration / 60} Minuten. Das Material und das Schreibfeld erscheinen beim Start.`,
    prepare: prepareWriting,
    describe: describeWriting,
    review: WritingReview.render,
    describeReview: WritingReview.describe,
    describeDraft: record => record.start ? draftBlock(record, `### Offene Arbeitsfassung · Schreiben-D${record.task.number}`) : [],
    submitLabel: "Text abgeben",
    completionNotice: "Laden Sie das Schreibprotokoll herunter.",
    finalNotes: "Rechtschreibhilfen, Unterbrechungen und weitere Bedingungen (optional)",
    nextSection: { label: "Weiter zum Sprechtraining", href: "../testdaf-digital-speaking-run/index.html" },
  });
}
