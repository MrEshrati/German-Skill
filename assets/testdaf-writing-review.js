"use strict";

const WritingReview = (() => {
  const levels = ["Noch offen", "Im ersten Text belegt", "Nacharbeiten"];

  function available(attempt, section) {
    if (!attempt.end) return [];
    return attempt.results.filter(record => record.start != null && record.end != null &&
      ["Zeitlimit", "Abgegeben"].includes(record.outcome) &&
      (section === "Schreiben" ? [1, 2].includes(record.task.number) :
        record.task.kind === "writing" && record.task.key === "Schreiben"))
      .map(record => ({
        id: section === "Schreiben" ? `Schreiben-D${record.task.number}` : "Schreiben",
        title: section === "Schreiben" ? `D${record.task.number}` : "Schreiben",
        paper: section !== "Schreiben",
        record,
      }));
  }

  function newReview(guide, paper) {
    return { paper, checks: guide.checks.map(check => ({ name: check.name, status: levels[0] })), priority: "", note: "" };
  }

  function describe(attempt) {
    if (!attempt.writingReviews?.size) return [];
    const lines = ["", "## Schreiben · Selbstbeurteilung nach der Abgabe", "",
      "Die folgenden Angaben stammen aus der manuellen Selbstbeurteilung des Lernenden."];
    for (const [id, review] of attempt.writingReviews) {
      lines.push("", `### Selbstbeurteilung · ${id}`);
      if (review.paper) lines.push("- Erste endgültige handschriftliche Fassung liegt nach eigener Angabe vor.");
      for (const check of review.checks) lines.push(`- ${check.name} · ${check.status}`);
      lines.push(`- Priorität für die Überarbeitung · ${review.priority || "Noch offen"}`);
      if (review.note) lines.push(`- Eigener Textbeleg oder nächster Schritt · ${review.note}`);
    }
    return lines;
  }

  function showOriginal(panel, entry) {
    const { record, paper } = entry;
    const material = add("details", panel);
    add("summary", material, "Aufgabenstellung und Quellen erneut ansehen");
    if (record.task.guidance) appendMarked(add("p", material), record.task.guidance);
    for (const part of record.task.source) {
      if (part.startsWith("## ")) add("h3", material, part.slice(3));
      else appendMarked(add("p", material), part);
    }
    if (record.task.table) renderTable(material, record.task.table);
    if (record.task.caption) add("p", material, record.task.caption);
    for (const part of record.task.following || []) {
      if (part.startsWith("## ")) add("h3", material, part.slice(3));
      else appendMarked(add("p", material), part);
    }
    if (paper) {
      add("p", panel, "Vergleichen Sie die folgenden Hinweise mit Ihren ersten handschriftlichen Seiten. Halten Sie Korrekturen getrennt fest.");
      if (record.pages) add("p", panel, "Dateinamen der Originalseiten · " + record.pages);
    } else {
      add("h3", panel, "Ihre erste abgegebene Fassung");
      const original = record.answers.text || "";
      add("p", panel, `${wordCount(original)} Wörter (ungefähr)`);
      add("pre", panel, original.trim() ? original : "(Keine Antwort abgegeben.)", "review-original");
    }
  }

  function showGuide(panel, entry, guide, review, changed) {
    showOriginal(panel, entry);
    add("h3", panel, guide.title);
    add("p", panel, "Suchen Sie für jeden Punkt einen Beleg im ersten Text. Wählen Sie danach eine Priorität für die nächste Übung.");
    const list = add("ol", panel, "", "review-items");
    guide.checks.forEach((check, index) => {
      const item = add("li", list);
      add("strong", item, check.name);
      add("p", item, check.evidence);
      add("p", item, "Übung · " + check.repair);
      const label = add("label", item, "Selbstbeurteilung · " + check.name, "field");
      const select = add("select", label);
      for (const level of levels) add("option", select, level).value = level;
      select.addEventListener("change", () => {
        review.checks[index].status = select.value;
        changed();
      });
    });
    const priorityLabel = add("label", panel, "Meine Priorität für die nächste Übung", "field");
    const priority = add("select", priorityLabel);
    add("option", priority, "Noch offen").value = "";
    for (const check of guide.checks) add("option", priority, check.name).value = check.name;
    priority.addEventListener("change", () => {
      review.priority = priority.value;
      changed();
    });
    const noteLabel = add("label", panel, "Eigener Textbeleg, Seite oder nächster Schritt (optional)", "field");
    const note = add("input", noteLabel);
    note.type = "text";
    note.addEventListener("input", () => {
      review.note = note.value;
      changed();
    });
    add("p", panel, "Übertragen Sie die gewählte Priorität anschließend auf eine neue Aufgabe mit unbekanntem Thema oder neuen Quellen.");
    const link = add("a", panel, "Weitere Schreibaufgaben zur Überprüfung");
    link.href = "../testdaf-writing-transfer/start.md";
    link.target = "_blank";
    link.rel = "noopener";
  }

  function render(attempt, section, changed) {
    const entries = available(attempt, section);
    if (!entries.length) return;
    const region = add("section", byId("review"), "", "writing-review");
    const heading = add("h2", region, "Schreiben · Selbstcheck");
    heading.id = "writing-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Hier beurteilen Sie Ihren ersten Text selbst. Die Hinweise dienen der Überarbeitung und einer neuen Übung. Laden Sie das Protokoll nach der Selbstbeurteilung erneut herunter.", "notice");
    for (const entry of entries) {
      const panel = add("details", region, "", "review-panel");
      add("summary", panel, entry.title + " · Ersten Text prüfen");
      const confirmations = entry.paper ? ["Meine erste endgültige handschriftliche Fassung liegt vollständig vor."] : [];
      addRehearsalReviewControl(panel, entry.title, confirmations, async () => {
        const guides = await loadRehearsalKeys("../testdaf-writing-review-guide.js", () => window.WRITING_REVIEW_GUIDE);
        return guides[entry.id];
      }, guide => {
        const review = newReview(guide, entry.paper);
        showGuide(panel, entry, guide, review, changed);
        attempt.reviewed ??= new Map();
        attempt.reviewed.set(entry.id, new Date().toISOString());
        attempt.writingReviews ??= new Map();
        attempt.writingReviews.set(entry.id, review);
        changed();
      }, {
        name: "Leitfaden",
        loading: "Der Leitfaden wird geladen.",
        failure: "Der Leitfaden konnte nicht geladen werden.",
      });
    }
  }

  return { available, newReview, describe, render };
})();

if (typeof module !== "undefined") module.exports = WritingReview;
