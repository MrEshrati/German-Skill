"use strict";

const SpeakingReview = (() => {
  const levels = ["Noch offen", "In der ersten Aufnahme belegt", "Nacharbeiten"];
  const commonChecks = [
    {
      name: "Aufbau, sprachliche Mittel und Register",
      evidence: "Hören Sie, ob Ihr Beitrag für die angesprochene Person verständlich aufgebaut ist. Achten Sie auf klare Satzbezüge, Wortwahl, Grammatik und eine zum Gesprächsanlass passende Anrede oder Ausdrucksweise.",
      repair: "Wählen Sie eine schwer verständliche Stelle. Ordnen Sie den Gedanken neu und formulieren Sie ihn als kurze zusammenhängende gesprochene Passage (30 Sekunden).",
    },
    {
      name: "Aussprache, Sprechfluss und Zeit",
      evidence: "Hören Sie auf verständliche Wörter, sinnvolle Betonung, Pausen und stockende oder abgebrochene Stellen. Prüfen Sie, ob die verfügbaren Sekunden für die entscheidenden Auftragsaspekte genutzt wurden. Eine früh beendete vollständige Antwort ist möglich.",
      repair: "Sprechen Sie eine schwer verständliche Passage nochmals in klaren Sinneinheiten und hören Sie beide Varianten im Vergleich (30 Sekunden).",
    },
  ];

  function played(record, label, path) {
    return record.media?.some(media => media.label === label && media.path === path &&
      media.start != null && media.end != null && media.start <= media.end && media.end <= record.answerStart);
  }

  function available(attempt, section) {
    if (!attempt.end) return [];
    const entries = [];
    for (const record of attempt.results) {
      const { task } = record;
      const code = section === "Sprechen" ? `D${task.number}` : task.mediaTitle;
      if (!/^[DP][1-7]$/.test(code) || !task.cue ||
          !["Zeitlimit", "Abgegeben"].includes(record.outcome) ||
          record.start == null || record.answerStart == null || record.end == null ||
          record.answerStart < record.start || record.end < record.answerStart ||
          !played(record, "Antwortaufforderung", task.cue) ||
          (task.contribution && !played(record, "Beitrag", task.contribution))) continue;
      const browser = record.method === "Browser" && record.audio?.size > 0 && !record.partial;
      const external = record.method === "Separates Gerät";
      if (browser || external) entries.push({ id: `Sprechen-${code}`, code, record, browser });
    }
    return entries;
  }

  function withDeliveryChecks(guide) {
    return { checks: [...guide.checks, ...commonChecks] };
  }

  function newReview(entry, guide) {
    return {
      method: entry.record.method, contribution: Boolean(entry.record.task.contribution),
      checks: guide.checks.map(check => ({ name: check.name, status: levels[0] })), priority: "", note: "",
    };
  }

  function describe(attempt) {
    if (!attempt.speakingReviews?.size) return [];
    const lines = ["", "## Sprechen · Selbstbeurteilung nach der Abgabe", "",
      "Die folgenden Angaben stammen aus der manuellen Selbstbeurteilung des Lernenden."];
    for (const [id, review] of attempt.speakingReviews) {
      lines.push("", `### Selbstbeurteilung · ${id}`,
        `- Erste Aufnahme vollständig abgehört, Ton hörbar · ${review.method} · selbst bestätigt`,
        `- Antwortaufforderung${review.contribution ? " und Hörbeitrag" : ""} in der Aufgabe vollständig gehört · selbst bestätigt`);
      for (const check of review.checks) lines.push(`- ${check.name} · ${check.status}`);
      lines.push(`- Priorität für die nächste Übung · ${review.priority || "Noch offen"}`);
      if (review.note) lines.push(`- Eigene Dateiangabe, Zeitmarke oder nächster Schritt · ${review.note}`);
    }
    return lines;
  }

  function audioPlayer(parent, src, label) {
    const audio = add("audio", parent);
    audio.controls = true;
    audio.preload = "metadata";
    audio.setAttribute("aria-label", label);
    audio.src = src;
  }

  function showGuide(panel, entry, guide, review, changed) {
    const { task } = entry.record;
    const material = showReviewMaterial(panel, task);
    if (task.contribution) {
      add("p", material, "Hörbeitrag zur Nachbesprechung erneut anhören.");
      audioPlayer(material, "../" + task.contribution, "Hörbeitrag " + entry.code);
    }
    add("p", panel, "Hören Sie auf konkrete Stellen in der ersten Aufnahme. Prüfen Sie Inhalt und sprachliche Umsetzung. Notieren Sie eine Zeitmarke und wählen Sie eine Übung für die nächste unabhängige Antwort.");
    showReviewChecklist(panel, guide, review, changed, levels, "Eigene Dateiangabe, Zeitmarke oder nächster Schritt (optional)");
    const link = add("a", panel, "Weitere Sprechaufgaben zur Überprüfung");
    link.href = "../testdaf-speaking-transfer/start.md";
    link.target = "_blank";
    link.rel = "noopener";
  }

  function render(attempt, section, changed) {
    const entries = available(attempt, section);
    if (!entries.length) return;
    const region = add("section", byId("review"), "", "speaking-review");
    const heading = add("h2", region, "Sprechen · Selbstcheck");
    heading.id = "speaking-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Beurteilen Sie Ihre abgegebenen Antworten anhand der ersten Aufnahmen. Die Hinweise unterstützen die nächste Übung. Laden Sie das Protokoll anschließend erneut herunter und bewahren Sie die Audiodateien auf.", "notice");
    for (const entry of entries) {
      const panel = add("details", region, "", "review-panel");
      add("summary", panel, entry.code + " · Erste Aufnahme prüfen");
      if (entry.browser) audioPlayer(panel, entry.record.previewUrl, entry.code + " · Erste Aufnahme erneut anhören");
      else add("p", panel, "Spielen Sie Ihre erste Originalaufnahme auf dem separaten Gerät ab. Geben Sie später den Dateinamen oder die Zeitmarke an.");
      const confirmations = ["Meine erste Originalaufnahme liegt vollständig vor. Ich habe sie vollständig abgehört und der Ton ist hörbar.",
        entry.record.task.contribution
          ? "Ich habe den Hörbeitrag und die Antwortaufforderung während der Aufgabe vollständig und verständlich gehört."
          : "Ich habe die Antwortaufforderung während der Aufgabe vollständig und verständlich gehört."];
      addRehearsalReviewControl(panel, entry.code, confirmations, async () => {
        const guides = await loadRehearsalKeys("../testdaf-speaking-review-guide.js", () => window.SPEAKING_REVIEW_GUIDE);
        return withDeliveryChecks(guides[entry.code]);
      }, guide => {
        const review = newReview(entry, guide);
        showGuide(panel, entry, guide, review, changed);
        attempt.reviewed ??= new Map();
        attempt.reviewed.set(entry.id, new Date().toISOString());
        attempt.speakingReviews ??= new Map();
        attempt.speakingReviews.set(entry.id, review);
        changed();
      }, {
        name: "Leitfaden",
        loading: "Der Leitfaden wird geladen.",
        failure: "Der Leitfaden konnte nicht geladen werden.",
      });
    }
  }

  return { available, withDeliveryChecks, newReview, describe, render };
})();

if (typeof module !== "undefined") module.exports = SpeakingReview;
