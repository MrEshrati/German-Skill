"use strict";

const MiniReceptiveReview = (() => {
  const evidence = typeof module !== "undefined" ? require("./review-evidence.js") : MiniReviewEvidence;

  function eligible(attempt, form) {
    if (!attempt.end || !["digital", "paper"].includes(attempt.mode)) return [];
    const paper = attempt.mode === "paper";

    const final = (section, workLabel, transferLabel) => {
      const work = evidence.finalPhase(attempt, section, workLabel);
      if (!work) return undefined;
      if (paper) return evidence.finalPhase(attempt, section, transferLabel);
      return Array.isArray(work.answer) ? work : undefined;
    };
    const reading = final(0, "Lesen · Text und Aussagen", "Lesen · Antwortblatt");
    const playback = evidence.playback(attempt, 1, "Hören · Beitrag", form.listening.track, paper ? 2 : 1);
    const listening = playback ? final(1, "Hören · Aussagen", "Hören · Antwortblatt") : undefined;
    const result = [];
    if (reading) result.push({ section: "Lesen", paper, answers: paper ? undefined : reading.answer, statements: form.reading.items });
    if (listening) result.push({ section: "Hören", paper, answers: paper ? undefined : listening.answer, statements: form.listening.items });
    return result;
  }

  function compare(section, answers, key) {
    const listening = section === "Hören";
    if (!answers) return {
      summary: "Vergleichen Sie die Lösungen mit Ihrem ersten endgültigen Antwortblatt.",
      rows: key.map(([expected, evidence]) => ({ expected, evidence })),
    };
    const rows = key.map(([expected, evidence], index) => {
      const actual = listening ? answers.includes(index + 1) : answers[index] || "";
      return { expected, actual, evidence, correct: actual === expected };
    });
    if (!listening) return {
      summary: `${rows.filter(row => row.correct).length} von ${rows.length} Aussagen richtig eingeordnet.`,
      rows,
    };
    const hits = rows.filter(row => row.expected && row.actual).length;
    const extra = rows.filter(row => !row.expected && row.actual).length;
    const count = answers.length !== 2 ? ` Gefordert sind zwei Markierungen. Sie haben ${answers.length} gesetzt.` : "";
    const summary = `${hits} von 2 falschen Aussagen erkannt. Zusätzliche Markierungen · ${extra}.${count}`;
    return { summary, rows };
  }

  function showReview(panel, review, key) {
    const { summary, rows } = compare(review.section, review.answers, key);
    const status = add("p", panel, summary, "review-result");
    status.setAttribute("role", "status");
    const list = add("ol", panel, "", "review-items");
    rows.forEach((row, index) => {
      const item = add("li", list);
      add("strong", item, review.statements[index]);
      const listening = review.section === "Hören";
      const solution = listening ? (row.expected ? "markieren" : "frei lassen") : row.expected;
      if (review.paper) add("p", item, `Lösung · ${solution}`);
      else {
        const answer = listening ? (row.actual ? "markiert" : "frei gelassen") : row.actual || "offengelassen";
        add("p", item, `${row.correct ? "Richtig" : "Abweichung"} · Ihre Antwort ${answer} · Lösung ${solution}`);
      }
      add("p", item, row.evidence);
    });
  }

  function render(container, attempt, form, onReveal) {
    const reviews = eligible(attempt, form);
    if (!reviews.length) return;
    const region = add("section", container, "", "receptive-review");
    const heading = add("h2", region, "Selbstcheck");
    heading.id = "receptive-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Vergleichen Sie Ihre ersten Antworten mit den Lösungen dieser Übung. Das Protokoll hält fest, welche Lösungen Sie öffnen.", "notice");
    for (const review of reviews) {
      const panel = add("div", region, "", "review-panel");
      const confirmations = [];
      if (review.paper) confirmations.push(`Mein erstes endgültiges Papier-Antwortblatt für ${review.section} liegt vor.`);
      if (review.section === "Hören") {
        confirmations.push(review.paper ? "Ich habe beide Wiedergaben vollständig und verständlich gehört." :
          "Ich habe den Hörtext vollständig und verständlich gehört.");
      }
      addRehearsalReviewControl(panel, review.section, confirmations, async () => {
        const keys = (await loadRehearsalKeys("review-keys.js", () => window.MINI_RECEPTIVE_KEYS))[attempt.form];
        if (keys?.materialId !== form.materialId) throw new Error("Review key does not match the delivered form");
        return keys[review.section];
      }, key => {
        showReview(panel, review, key);
        attempt.reviewed.set(review.section, new Date().toISOString());
        onReveal();
      });
    }
  }

  return { eligible, compare, render };
})();

if (typeof module !== "undefined") module.exports = MiniReceptiveReview;
