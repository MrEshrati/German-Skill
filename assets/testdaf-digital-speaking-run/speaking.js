"use strict";

if (window.SPEAKING_TASKS) {
  initDigitalSession({
    tasks: window.SPEAKING_TASKS,
    section: "Sprechen",
    name: "Sprechtraining",
    report: "Sprechprotokoll",
    slug: "sprechen",
    intro: "Sie bearbeiten alle sieben Sprechaufgaben aus Digitaltraining 1. Prüfen Sie Ton und Mikrofon vorab mit anderem Material.",
    storageNotice: "Wählen Sie je Aufgabe die Browseraufnahme oder ein separates Gerät. Im Browser beginnt die Aufnahme erst nach der Antwortaufforderung. Laden Sie die Originaldateien und das Protokoll vor dem Schließen herunter.",
    readyNotice: () => "Wählen Sie die Aufnahmemethode, um die Aufgabe zu öffnen.",
    ...speakingControls,
    review: SpeakingReview.render,
    describeReview: SpeakingReview.describe,
    completionNotice: "Laden Sie die Originalaufnahmen und das Protokoll herunter.",
    finalNotes: "Dateinamen, Zeitmarken, Hörbarkeit und weitere Bedingungen (optional)",
  });
}
