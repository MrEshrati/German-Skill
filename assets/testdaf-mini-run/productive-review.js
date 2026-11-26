"use strict";

const MiniProductiveReview = (() => {
  const evidence = typeof module !== "undefined" ? require("./review-evidence.js") : MiniReviewEvidence;
  const levels = ["Noch offen", "Im ersten Versuch belegt", "Nacharbeiten"];

  function available(attempt, form) {
    if (!attempt.end || !["digital", "paper"].includes(attempt.mode)) return [];
    const result = [];
    const writing = evidence.finalPhase(attempt, 2, "Schreiben · Aufgabe");
    if (writing && (attempt.mode === "paper" || typeof writing.answer === "string")) {
      result.push({ section: "Schreiben", paper: attempt.mode === "paper", answer: writing.answer });
    }
    const speaking = evidence.finalPhase(attempt, 3, "Sprechen · Antwortzeit");
    const browser = attempt.captureMethod === "Browser" && attempt.recording?.blob?.size > 0 && !attempt.recording.partial;
    const external = attempt.captureMethod === "Separates Gerät";
    if (speaking && (browser || external) && evidence.playback(attempt, 3, "Sprechen · Beitrag", form.speaking.track, 1) &&
        evidence.playback(attempt, 3, "Sprechen · Signal", form.speaking.cue, 1)) {
      result.push({ section: "Sprechen", browser, method: attempt.captureMethod });
    }
    return result;
  }

  function guideFor(formGuide, entry) {
    if (entry.section === "Schreiben") {
      const taskCheck = entry.paper ? {
        name: "Begründete Empfehlung",
        evidence: "Die papiernahe Aufgabe verlangt die Beschreibung, eine Empfehlung zu beiden Angeboten, eine Begründung und eine Einschränkung der Datengrundlage. Beide begründeten Entscheidungen sind möglich.",
        repair: "Schreiben Sie von Hand zwei Sätze zur Empfehlung und einen Satz zur Bedingung oder Einschränkung (4 Minuten).",
      } : {
        name: "Quellen zusammenfassen",
        evidence: "Fassen Sie die zentralen Aussagen aus Text und Tabelle in eigenen Worten für die Seminargruppe zusammen. Die Aufgabe nennt etwa 100–140 Wörter und fragt nach der Aussagekraft der Untersuchung.",
        repair: "Verbinden Sie Zahlenvergleich und Aussagegrenze in einem knappen Abschnitt, ohne ganze Quellsätze zu übernehmen (4 Minuten).",
      };
      return { checks: [...formGuide.writing, taskCheck, {
        name: "Zusammenhang und sprachliche Mittel",
        evidence: "Prüfen Sie Absatzfunktionen, Verknüpfungen, klare Bezüge, Wortwahl und sprachliche Verständlichkeit. Prüfen Sie bei handschriftlicher Arbeit auch die Lesbarkeit Ihrer ersten Fassung.",
        repair: "Überarbeiten Sie einen Übergang und zwei unklare Sätze auf einem separaten Blatt oder in einer neuen Datei (4 Minuten).",
      }] };
    }
    return { checks: [...formGuide.speaking, {
      name: "Aufbau und passende Ausdrucksweise",
      evidence: "Prüfen Sie im Audio, ob die Zuhörenden dem Beitrag folgen können und ob Quellenattribution, Wortwahl und Satzbezüge Ihre Aussage deutlich machen.",
      repair: "Formulieren Sie eine unklare Stelle neu und sprechen Sie sie als kurzen, zusammenhängenden Beitrag (30 Sekunden).",
    }, {
      name: "Aussprache, Sprechfluss und Zeit",
      evidence: "Hören Sie auf verständliche Aussprache, sinnvolle Betonung und Pausen. Prüfen Sie, ob die Auftragsaspekte in der Antwortzeit vorkommen. Eine früh beendete vollständige Antwort ist möglich.",
      repair: "Sprechen Sie eine schwer verständliche Passage in Sinneinheiten erneut und vergleichen Sie beide Aufnahmen (30 Sekunden).",
    }] };
  }

  function newReview(entry, guide) {
    return { paper: entry.paper, method: entry.method, checks: guide.checks.map(check => ({ name: check.name, status: levels[0] })), priority: "", note: "" };
  }

  function describe(attempt) {
    if (!attempt.productiveReviews?.size) return [];
    const lines = ["", "## Schreiben und Sprechen · Selbstbeurteilung nach der Abgabe", "",
      "Die folgenden Angaben stammen aus der manuellen Selbstbeurteilung des Lernenden."];
    for (const [section, review] of attempt.productiveReviews) {
      lines.push("", `### Selbstbeurteilung · ${section}`);
      if (review.paper) lines.push("- Erste endgültige handschriftliche Fassung liegt nach eigener Angabe vor.");
      if (review.method) lines.push(`- Erste Aufnahme vollständig abgehört, Ton hörbar · ${review.method} · selbst bestätigt`,
        "- Beitrag und Sprechsignal während der Aufgabe vollständig gehört · selbst bestätigt");
      for (const check of review.checks) lines.push(`- ${check.name} · ${check.status}`);
      lines.push(`- Priorität für die nächste Übung · ${review.priority || "Noch offen"}`);
      if (review.note) lines.push(`- Eigener Beleg oder nächster Schritt · ${review.note}`);
    }
    return lines;
  }

  function player(parent, src, label) {
    const audio = add("audio", parent);
    audio.controls = true;
    audio.preload = "metadata";
    audio.setAttribute("aria-label", label);
    audio.src = src;
  }

  function showGuide(panel, form, entry, guide, review, changed) {
    const materials = add("details", panel);
    add("summary", materials, "Aufgabenstellung und Quellen erneut ansehen");
    if (entry.section === "Schreiben") {
      renderWritingMaterial(materials, form.writing, entry.paper ? "paper" : "digital");
      if (entry.paper) add("p", panel, "Vergleichen Sie die Hinweise mit Ihrer ersten handschriftlichen Fassung.");
      else {
        add("h3", panel, "Ihre erste abgegebene Fassung");
        add("pre", panel, entry.answer.trim() ? entry.answer : "(Keine Antwort abgegeben.)", "review-original");
      }
    } else {
      add("p", materials, form.speaking.context);
      player(materials, "../" + form.speaking.track, "Beitrag erneut anhören");
      player(materials, "../" + form.speaking.cue, "Sprechsignal erneut anhören");
    }
    add("p", panel, "Suchen Sie für jeden Punkt einen konkreten Beleg im ersten Versuch. Wählen Sie dann eine Priorität für eine neue Übung.");
    showReviewChecklist(panel, guide, review, changed, levels, "Textstelle, Dateiname, Zeitmarke oder nächster Schritt (optional)");
    add("p", panel, "Wählen Sie danach eine noch unbekannte Aufgabe desselben Teils für einen neuen unabhängigen Versuch.");
  }

  function render(container, attempt, form, changed) {
    const entries = available(attempt, form);
    if (!entries.length) return;
    const region = add("section", container, "", "writing-review");
    const heading = add("h2", region, entries.map(entry => entry.section).join(" und ") + " · Selbstcheck");
    heading.id = "productive-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Beurteilen Sie Ihren ersten Versuch anhand der Hinweise. Speichern Sie Ihre Überarbeitung separat und laden Sie das Protokoll erneut herunter.", "notice");
    for (const entry of entries) {
      const panel = add("details", region, "", "review-panel");
      add("summary", panel, entry.section + " · Ersten Versuch prüfen");
      const confirmations = [];
      if (entry.paper) confirmations.push("Meine erste endgültige handschriftliche Fassung liegt vollständig vor.");
      if (entry.section === "Sprechen") {
        if (entry.browser) player(panel, attempt.recording.previewUrl, "Erste Sprechaufnahme erneut anhören");
        else add("p", panel, "Hören Sie Ihre erste Originalaufnahme auf dem separaten Gerät ab.");
        confirmations.push("Meine erste Originalaufnahme liegt vollständig vor. Ich habe sie vollständig abgehört und der Ton ist hörbar.",
          "Ich habe den Beitrag und das Sprechsignal während der Aufgabe vollständig und verständlich gehört.");
      }
      addRehearsalReviewControl(panel, entry.section, confirmations, async () => {
        const keys = (await loadRehearsalKeys("productive-guide.js", () => window.MINI_PRODUCTIVE_GUIDE))[attempt.form];
        if (keys?.materialId !== form.materialId) throw new Error("Guide does not match the delivered form");
        return guideFor(keys, entry);
      }, guide => {
        const review = newReview(entry, guide);
        showGuide(panel, form, entry, guide, review, changed);
        attempt.reviewed.set(entry.section, new Date().toISOString());
        attempt.productiveReviews ??= new Map();
        attempt.productiveReviews.set(entry.section, review);
        changed();
      }, {
        name: "Leitfaden",
        loading: "Der Leitfaden wird geladen.",
        failure: "Der passende Leitfaden konnte nicht geladen werden.",
      });
    }
  }

  return { available, guideFor, newReview, describe, render };
})();

if (typeof module !== "undefined") module.exports = MiniProductiveReview;
