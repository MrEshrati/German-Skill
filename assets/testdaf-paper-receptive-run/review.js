"use strict";

const PaperReceptiveReview = (() => {
  const submittedPhase = record => record && ["Abgegeben", "Zeitlimit"].includes(record.outcome);

  function completedListening(record) {
    if (!submittedPhase(record)) return false;
    return record.task.response.every((_, index) => {
      const number = index + 1;
      const playback = record.media?.some(play => play.label === `Wiedergabe ${number}` &&
        play.path === record.task.track && play.start != null && play.end != null && play.end >= play.start);
      const window = record.windows?.some(phase => phase.number === number && phase.start != null &&
        phase.end != null && phase.end >= phase.start);
      return playback && window;
    });
  }

  function available(attempt) {
    if (!attempt.end || !["typed", "paper"].includes(attempt.mode)) return [];
    const records = new Map(attempt.results.map(record => [record.task.key, record]));
    const reading = records.get("Lesen-Arbeit");
    const readingTransfer = records.get("Lesen-Antwortbogen");
    const listeningTransfer = records.get("Hören-Antwortbogen");
    const result = [];
    if (submittedPhase(reading) && submittedPhase(readingTransfer)) {
      reading.task.groups.forEach((group, index) => result.push({
        id: "Lesen-" + (index + 1), title: "Lesen " + (index + 1), items: group.items, fixed: true,
        work: reading.answers, final: readingTransfer.answers, prefix: "",
      }));
    }
    if (submittedPhase(listeningTransfer)) {
      for (const step of ["P1", "P2", "P3"]) {
        const record = records.get("Hören-" + step);
        if (completedListening(record)) result.push({
          id: record.task.key, title: "Hören " + step, items: record.task.items, fixed: record.task.choices.length > 0,
          listening: true, firstPass: record.firstPass, work: record.answers, final: listeningTransfer.answers,
          prefix: step + "-",
        });
      }
    }
    return result;
  }

  function compare(review, key, typed) {
    const rows = review.items.map(({ id, text }) => {
      const { answer, evidence } = key[id];
      const row = { id: review.prefix + id, text, answer, evidence };
      if (typed) {
        const work = review.work[id] || "";
        const final = review.final[review.prefix + id] || "";
        row.work = work || "—";
        row.final = final || "—";
        row.changed = final !== work;
        if (review.firstPass) row.firstPass = review.firstPass[id] || "—";
        if (review.fixed) row.correct = final === answer;
      }
      return row;
    });
    if (!typed) return { rows, summary: "Vergleichen Sie die Lösungen mit Ihrem ersten übertragenen Papierbogen." };
    const changes = rows.filter(row => row.changed).length;
    const note = `Abweichende Einträge bei der Übertragung · ${changes}.`;
    if (!review.fixed) return {
      rows, note,
      summary: "Vergleichen Sie die endgültigen Stichpunkte mit den Kerninformationen. Sinngleiche Antworten sind möglich.",
    };
    const correct = rows.filter(row => row.correct).length;
    const blanks = rows.filter(row => row.final === "—").length;
    return { rows, note, summary: `${correct} von ${rows.length} Antworten auf dem endgültigen Bogen richtig. Offen · ${blanks}.` };
  }

  function show(panel, result) {
    const status = add("p", panel, result.summary, "review-result");
    status.setAttribute("role", "status");
    if (result.note) add("p", panel, result.note);
    const list = add("ul", panel, "", "review-items");
    for (const row of result.rows) {
      const item = add("li", list);
      add("strong", item, `${row.id} · ${row.text}`);
      if (row.firstPass !== undefined) add("p", item, `Erste Arbeitsfassung P3 · ${row.firstPass}`);
      if (row.work !== undefined) add("p", item, `${row.firstPass === undefined ? "Arbeitsantwort" : "Zweite Arbeitsfassung P3"} · ${row.work}`);
      if (row.final !== undefined) {
        add("p", item, `Endgültige Antwort · ${row.final}${row.changed ? " · Abweichung bei der Übertragung" : ""}`);
      }
      add("p", item, `Lösung · ${row.answer}`);
      add("p", item, row.evidence);
    }
  }

  function render(attempt, _section, onReveal) {
    const reviews = available(attempt);
    if (!reviews.length) return;
    const typed = attempt.mode === "typed";
    const region = add("section", byId("review"), "", "receptive-review");
    const heading = add("h2", region, "Selbstcheck");
    heading.id = "receptive-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Prüfen Sie die endgültigen Antworten nach der Übertragung. Wenn Sie die vier Teile als durchgehenden Versuch bearbeiten, speichern Sie das Protokoll und öffnen Sie die Lösungen in der Nachbesprechung.", "notice");

    for (const review of reviews) {
      const panel = add("details", region, "", "review-panel");
      add("summary", panel, review.title + " · Antwortbogen prüfen");
      const confirmations = [];
      if (!typed) confirmations.push("Mein erster übertragener Papierbogen liegt vor.");
      if (review.listening) confirmations.push("Ich habe alle vorgesehenen Wiedergaben dieser Aufgabe vollständig und verständlich gehört.");
      addRehearsalReviewControl(panel, review.title, confirmations, async () => {
        const keys = await loadRehearsalKeys("review-keys.js", () => window.PAPER_RECEPTIVE_KEYS);
        return keys[review.id];
      }, key => {
        show(panel, compare(review, key, typed));
        attempt.reviewed ??= new Map();
        attempt.reviewed.set(review.id, new Date().toISOString());
        onReveal();
      });
    }
  }

  return { available, compare, render };
})();

if (typeof module !== "undefined") module.exports = PaperReceptiveReview;
