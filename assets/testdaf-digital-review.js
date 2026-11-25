"use strict";

const DigitalReceptiveReview = (() => {
  function eligible(record, section) {
    if (!["Zeitlimit", "Abgegeben"].includes(record.outcome)) return false;
    if (section === "Lesen") return true;
    const { task, track } = record;
    if (record.answerStart == null || !track || ![task.track, task.audio].includes(track)) return false;
    const complete = (path, label) => record.media?.some(media =>
      media.path === path && media.label === label && media.start != null && media.end != null && media.end >= media.start);
    const orientation = track === task.audio ? task.audioOrientation : task.orientation;
    return Boolean(complete(track, "Hörtext") && (!orientation || complete(orientation, "Stimmen kennenlernen")));
  }

  function checkOrder(answers, key) {
    const order = key.answers.map((_, index) => answers[index + 1] || "");
    const directedLinks = order.slice(0, -1).map((part, index) => part + "→" + order[index + 1]);
    const expectedLinks = key.answers.slice(0, -1).map((part, index) => part + "→" + key.answers[index + 1]);
    const hits = expectedLinks.filter(link => directedLinks.includes(link));
    const filled = order.filter(Boolean);
    const duplicates = [...new Set(filled.filter((part, index) => filled.indexOf(part) < index))];
    return {
      summary: `${hits.length} von ${expectedLinks.length} Nachbarschaften richtig.`,
      note: key.note,
      rows: [
        { label: "Reihenfolge", actual: order.map(part => part || "—").join(" → "), expected: key.answers.join(" → ") },
        { label: "Richtige Nachbarschaften", actual: hits.join(", ") || "keine" },
        { label: "Offene Positionen", actual: order.length - filled.length },
        { label: "Mehrfach verwendete Segmente", actual: duplicates.join(", ") || "keine" },
      ],
    };
  }

  function checkSelections(task, answers, key) {
    const expected = key.answers;
    const actual = Object.keys(answers).filter(id => answers[id] === true);
    const hits = expected.filter(id => actual.includes(id));
    const extra = actual.filter(id => !expected.includes(id));
    const labels = task.kind === "summary"
      ? Object.fromEntries(task.items)
      : Object.fromEntries([...task.text.matchAll(/([^\s\[\]]+)\[(\d+)\]/g)].map(([, word, id]) => [id, word]));
    return {
      summary: `${hits.length} von ${expected.length} gesuchten IDs erkannt. Zusätzliche Markierungen · ${extra.length}.`,
      note: key.note,
      rows: [...expected, ...extra].map(id => ({
        label: `${id} · ${labels[id]}`, actual: actual.includes(id) ? "markiert" : "frei gelassen",
        expected: expected.includes(id) ? "markieren" : "frei lassen",
        evidence: key.evidence?.[id],
      })),
    };
  }

  function reviewTask(task, answers, key) {
    if (task.kind === "order") return checkOrder(answers, key);
    if (task.kind === "summary" || task.kind === "words") return checkSelections(task, answers, key);
    const rows = key.answers.map((expected, index) => {
      const id = String(index + 1);
      const item = task.items[index];
      const label = Array.isArray(item) ? item[0] : item;
      return { label: `${id} · ${label}`, actual: answers[id] || "—", expected, evidence: key.evidence?.[id] };
    });
    const result = { rows, note: key.note };
    if (task.kind === "notes") {
      result.summary = "Vergleichen Sie Ihre Stichpunkte mit den Kerninformationen. Sinngleiche Antworten sind möglich.";
      result.note = task.intro;
    } else if (task.kind === "groups") {
      const placements = rows.filter(row => row.expected !== "unbenutzt");
      const hits = placements.filter(row => row.actual === row.expected).length;
      const extra = rows.filter(row => row.expected === "unbenutzt" && row.actual !== "unbenutzt" && row.actual !== "—").length;
      const unused = rows.filter(row => row.actual === "unbenutzt").length;
      const blank = rows.filter(row => row.actual === "—").length;
      result.summary = `${hits} von ${placements.length} Platzierungen richtig. Zusätzliche Zuordnungen · ${extra}. ` +
        `Als unbenutzt markiert · ${unused}. Offen · ${blank}.`;
    } else {
      const hits = rows.filter(row => row.actual === row.expected).length;
      result.summary = `${hits} von ${rows.length} Antworten richtig.`;
    }
    return result;
  }

  function showTask(container, result) {
    const summary = add("p", container, result.summary, "review-result");
    summary.setAttribute("role", "status");
    if (result.note) add("p", container, result.note);
    const list = add("ul", container, "", "review-items");
    for (const row of result.rows) {
      const item = add("li", list);
      add("strong", item, row.label);
      add("p", item, `Ihre Antwort · ${row.actual}`);
      if (row.expected !== undefined) add("p", item, `Lösung · ${row.expected}`);
      if (row.evidence) add("p", item, row.evidence);
    }
  }

  function render(attempt, section, onReveal) {
    const records = attempt.results.filter(record => eligible(record, section));
    if (!attempt.end || !records.length) return;
    const region = add("section", byId("review"), "", "receptive-review");
    const heading = add("h2", region, "Selbstcheck");
    heading.id = "receptive-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add("p", region, "Wenn Sie die vier Teile als durchgehenden Versuch bearbeiten, speichern Sie das Protokoll und prüfen Sie die Lösungen in der Nachbesprechung. Der Selbstcheck speichert, welche Lösungen Sie öffnen.", "notice");

    for (const record of records) {
      const task = record.task;
      const panel = add("details", region, "", "review-panel");
      add("summary", panel, `D${task.number} · Erste Antworten prüfen`);
      let audible;
      if (section === "Hören") {
        const label = add("label", panel, "", "check");
        audible = add("input", label);
        audible.type = "checkbox";
        label.append("Ich habe die Wiedergabe dieser Aufgabe vollständig und verständlich gehört.");
      }
      const reveal = add("button", panel, `Lösungen für D${task.number} öffnen`, "quiet");
      reveal.type = "button";
      reveal.disabled = Boolean(audible);
      audible?.addEventListener("change", () => { reveal.disabled = !audible.checked; });
      const loading = add("p", panel, "", "notice");
      loading.setAttribute("role", "status");
      loading.hidden = true;
      reveal.addEventListener("click", async () => {
        reveal.disabled = true;
        if (audible) audible.disabled = true;
        loading.hidden = false;
        loading.textContent = "Lösungen werden geladen.";
        try {
          const keys = await loadRehearsalKeys("../testdaf-digital-review-keys.js", () => window.DIGITAL_RECEPTIVE_KEYS);
          if (!panel.isConnected) return;
          const key = keys[section]?.[task.number];
          if (!key) throw new Error("Missing task key");
          showTask(panel, reviewTask(task, record.answers, key));
          loading.hidden = true;
          reveal.textContent = `Lösungen für D${task.number} geöffnet`;
          attempt.reviewed ??= new Map();
          attempt.reviewed.set(`${section}-D${task.number}`, new Date().toISOString());
          onReveal();
        } catch {
          if (!panel.isConnected) return;
          loading.textContent = "Die Lösungen konnten nicht geladen werden. Öffnen Sie die Übung aus dem vollständigen Ordner.";
          if (audible) audible.disabled = false;
          reveal.disabled = false;
        }
      });
    }
  }

  return { eligible, reviewTask, render };
})();

if (typeof module !== "undefined") module.exports = DigitalReceptiveReview;
