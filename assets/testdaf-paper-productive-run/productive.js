"use strict";

function preparePaperWriting(task) {
  button("Schreibzeit starten", () => {
    current.start = Date.now();
    current.stage = "writing";
    screen("Schreiben · Bearbeiten", "Planen und schreiben Sie von Hand. Bewahren Sie die erste endgültige Fassung auf.");
    renderSource(add("section", content, "", "writing-material"), task);
    countdown(task.duration, () => finishPaperProductive("Zeitlimit"));
    button("Schreibzeit abschließen", () => finishPaperProductive(Date.now() >= current.deadline ? "Zeitlimit" : "Abgegeben"));
    interruptionButton();
  });
}

function finishPaperProductive(outcome, proceed = true) {
  if (current.task.kind !== "writing") return endSpeaking(outcome, proceed);
  const record = current;
  if (record.stage === "handoff") {
    closeTask(record.writingOutcome, proceed);
    return;
  }
  record.end = Date.now();
  if (!proceed) {
    closeTask(outcome, false);
    return;
  }
  record.stage = "handoff";
  record.writingOutcome = outcome;
  const finalText = outcome === "Zeitlimit" || outcome === "Abgegeben";
  screen("Schreiben · Seiten sichern", finalText
    ? "Legen Sie den Stift ab. Fotografieren oder scannen Sie die abgegebene Fassung in Seitenreihenfolge."
    : "Sichern Sie die vorhandenen Seiten als unterbrochene Arbeitsfassung.");
  const label = add("label", content, "Dateinamen der Seiten in Reihenfolge (optional)", "field page-reference");
  const names = add("textarea", label, "", "short");
  names.placeholder = "Seite-01.jpg, Seite-02.jpg";
  names.addEventListener("input", () => { record.pages = names.value; });
  add("p", content, "Bewahren Sie die Fotos oder Scans separat auf und fügen Sie sie später dem Protokoll bei.", "notice");
  button("Weiter zu Sprechen", () => finishPaperProductive(outcome));
}

function describePaperProductive(record) {
  if (record.task.kind !== "writing") {
    const lines = describeSpeaking(record);
    if (record.task.mediaTitle === "P6" && run.results.some(result => result.task.mediaTitle === "P3")) {
      lines.push("- Dieselben Daten wurden bereits in P3 bereitgestellt.");
    }
    return lines;
  }
  const lines = [
    `- Schriftlicher Ausdruck von Hand · Zeitfenster ${record.task.duration} s`,
    submitted(record)
      ? "- Erste endgültige handschriftliche Fassung separat beifügen."
      : "- Vorhandene handschriftliche Arbeitsfassung separat beifügen und als unterbrochen kennzeichnen.",
  ];
  if (record.graphUnavailable) lines.push("- Grafik nicht geladen. Die Datentabelle war verfügbar.");
  if (record.pages) lines.push("", "Dateinamen in Seitenreihenfolge", "", record.pages);
  return lines;
}

if (window.PAPER_PRODUCTIVE_TASKS) {
  initDigitalSession({
    ...speakingControls,
    tasks: window.PAPER_PRODUCTIVE_TASKS,
    formName: "Papiertraining 1",
    formSlug: "papiertraining-1",
    name: "Papiertraining",
    report: "Schreib- und Sprechprotokoll",
    slug: "schreiben-sprechen",
    intro: "Schreiben Sie einen Text von Hand und bearbeiten Sie anschließend die sieben Sprechaufgaben.",
    storageNotice: "Bereiten Sie Papier und Stift vor. Testen Sie Ton und Mikrofon mit anderem Material. Laden Sie vor dem Schließen das Protokoll und die Browseraufnahmen herunter.",
    readyNotice: task => task.kind === "writing"
      ? `Sie haben ${task.duration / 60} Minuten. Die Aufgabe und die Grafik erscheinen mit dem Start.`
      : "Wählen Sie die Aufnahmemethode, um die Aufgabe zu öffnen.",
    prepare: task => task.kind === "writing" ? preparePaperWriting(task) : prepareSpeaking(task),
    endTask: finishPaperProductive,
    describe: describePaperProductive,
    review(attempt, section, changed) {
      WritingReview.render(attempt, section, changed);
      SpeakingReview.render(attempt, section, changed);
    },
    describeReview: attempt => [...WritingReview.describe(attempt), ...SpeakingReview.describe(attempt)],
    describeDraft(record) {
      if (record.stage !== "handoff") return [];
      return ["Schreibzeit beendet · " + record.writingOutcome, "", record.pages || "Dateinamen noch offen."];
    },
    completionNotice: "Laden Sie die Aufnahmen und das Protokoll herunter. Fügen Sie die handschriftlichen Originalseiten separat bei.",
    finalNotes: "Dateinamen, Zeitmarken, Hörbarkeit und weitere Bedingungen (optional)",
  });
}
