"use strict";

const StudyPlanner = (() => {
  const longer = typeof module !== "undefined" ? require("./rehearsals.js") : LongStudyReports;
  const resultTracker = typeof module !== "undefined" ? require("./results.js") : TestDaFResults;
  const cycleTracker = typeof module !== "undefined" ? require("./cycles.js") : LearningCycles;
  const forms = ["A", "B", "C"];
  const sections = ["Lesen", "Hören", "Schreiben", "Sprechen"];
  const statuses = ["Nicht gewählt", "Nicht begonnen", "Nicht vollständig", "Phasen abgeschlossen"];
  const budgets = { digital: [12, 12, 20, 10], paper: [13, 16, 20, 10] };
  const validMinutes = value => Number.isInteger(value) && value >= 0 && value <= 10080;
  const validMode = value => Object.hasOwn(budgets, value);
  const taskId = (form, section) => `${form}-${section}`;
  const knownIds = forms.flatMap(form => sections.map(section => taskId(form, section)));
  const longForms = Object.keys(longer.layouts);

  function initial() {
    return { version: 1, mode: "digital", minutes: 60, priority: "", reserve: "", manual: [], reports: [],
      observations: Object.fromEntries(sections.map(section => [section, ""])), ...resultTracker.defaults(), ...cycleTracker.defaults() };
  }

  function restoreState(state) {
    return { ...resultTracker.defaults(), ...cycleTracker.defaults(), ...state };
  }

  function oneIndex(lines, heading) {
    const found = lines.flatMap((line, index) => line === heading ? [index] : []);
    return found.length === 1 ? found[0] : -1;
  }

  function reportedPriorities(lines, summaryEnd) {
    let fence = "";
    const visible = lines.map((line, index) => {
      if (index < summaryEnd) return "";
      if (fence) {
        if (line === fence) fence = "";
        return "";
      }
      if (/^~{3,}$/.test(line)) {
        fence = line;
        return "";
      }
      return line;
    });
    const start = oneIndex(visible, "## Schreiben und Sprechen · Selbstbeurteilung nach der Abgabe");
    const end = oneIndex(visible, "## Für die Rückmeldung");
    const result = {};
    if (start < summaryEnd || end <= start) return result;
    const block = visible.slice(start + 1, end);
    for (const section of ["Schreiben", "Sprechen"]) {
      const index = oneIndex(block, `### Selbstbeurteilung · ${section}`);
      if (index < 0) continue;
      const next = block.findIndex((line, current) => current > index && line.startsWith("### "));
      const choices = block.slice(index + 1, next < 0 ? undefined : next)
        .filter(line => line.startsWith("- Priorität für die nächste Übung · "));
      if (choices.length !== 1) continue;
      const value = choices[0].slice("- Priorität für die nächste Übung · ".length).trim();
      if (value && value !== "Noch offen") result[section] = value;
    }
    return result;
  }

  function parse(name, text) {
    const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/);
    const id = lines[2]?.match(/^- Versuchs-ID ([0-9TZ.\-]+)$/)?.[1];
    const form = lines[3]?.match(/^- Original-Kurzübung ([ABC]) · (Digital|Papiernah)$/);
    const scope = lines[4]?.match(/^- Übungsumfang (Alle vier Teile|Lesen|Hören|Schreiben|Sprechen)$/)?.[1];
    const materialId = lines[5]?.match(/^- Material-ID ([0-9a-f]{12})$/)?.[1];
    const start = lines[6]?.match(/^- Beginn (.+)$/)?.[1];
    const end = lines[7]?.match(/^- Ende (.+)$/)?.[1];
    if (lines[0] !== "# TestDaF Kurztraining · Protokoll" || !id || !form || !scope || !materialId ||
        !start || !Number.isFinite(Date.parse(start)) || !end ||
        (end !== "Offen – Zwischenstand" && (!Number.isFinite(Date.parse(end)) || Date.parse(end) < Date.parse(start)))) {
      return { name, issue: "Kein vollständiger Kurztraining-Protokollkopf." };
    }

    // The report may contain arbitrary learner text. Require one unambiguous structured phase overview.
    const candidates = [];
    for (let index = 8; index < lines.length - 5; index++) {
      if (lines[index] !== "## Phasenübersicht" || lines[index + 1] !== "") continue;
      const values = sections.map((section, i) => {
        const prefix = `- ${section} · `;
        const line = lines[index + 2 + i];
        return line?.startsWith(prefix) ? line.slice(prefix.length) : "";
      });
      if (values.every(value => statuses.includes(value))) candidates.push({ values, end: index + 6 });
    }
    if (candidates.length !== 1) return { name, issue: "Phasenübersicht fehlt oder ist mehrdeutig." };
    const summary = candidates[0];
    const matchesScope = sections.every((section, index) => (scope !== "Alle vier Teile" && scope !== section) === (summary.values[index] === "Nicht gewählt"));
    if (!matchesScope) return { name, issue: "Übungsumfang und Phasenübersicht stimmen nicht überein." };
    const priorities = reportedPriorities(lines, summary.end);
    for (const section of sections) if (summary.values[sections.indexOf(section)] !== "Phasen abgeschlossen") delete priorities[section];
    return { name, id, form: form[1], mode: form[2] === "Digital" ? "digital" : "paper", materialId, scope, start, end,
      phases: Object.fromEntries(sections.map((section, i) => [section, summary.values[i]])), priorities };
  }

  function mergeReports(existing, imported) {
    const unique = new Map(existing.map(report => [JSON.stringify(report), report]));
    for (const report of imported) if (!report.issue) unique.set(JSON.stringify(report), report);
    return [...unique.values()];
  }

  function parseFile(name, text) {
    if (/^\uFEFF?# (?:Digitaltraining 1|Papiertraining 1|Sammelprotokoll) · /.test(text)) return longer.parse(name, text);
    const report = parse(name, text);
    return report.issue ? { reports: [], issues: [`${name} · ${report.issue}`] } : { reports: [report], issues: [] };
  }

  function validateState(state) {
    if (!state || state.version !== 1 || !validMode(state.mode) || !validMinutes(state.minutes) ||
        !["", ...sections].includes(state.priority) || !["", ...forms].includes(state.reserve) ||
        !Array.isArray(state.manual) || !state.manual.every(id => knownIds.includes(id)) ||
        !state.observations || !sections.every(section => typeof state.observations[section] === "string") ||
        !Array.isArray(state.reports) || !resultTracker.validState(restoreState(state)) || !cycleTracker.validState(restoreState(state))) return false;
    return state.reports.every(report => {
      if (!(report && typeof report.name === "string" && typeof report.id === "string" && validMode(report.mode) && Number.isFinite(Date.parse(report.start)) &&
      (report.end === "Offen – Zwischenstand" || (Number.isFinite(Date.parse(report.end)) && Date.parse(report.end) >= Date.parse(report.start))) &&
      report.phases && sections.every(section => statuses.includes(report.phases[section])) &&
      report.priorities && ["Schreiben", "Sprechen"].every(section => report.priorities[section] === undefined || typeof report.priorities[section] === "string"))) return false;
      if (longForms.includes(report.form)) return longer.validate(report);
      return forms.includes(report.form) && /^[0-9TZ.\-]+$/.test(report.id) && /^[0-9a-f]{12}$/.test(report.materialId) &&
        ["Alle vier Teile", ...sections].includes(report.scope) &&
        sections.every(section => ((report.scope !== "Alle vier Teile" && report.scope !== section) === (report.phases[section] === "Nicht gewählt")));
    });
  }

  function exposure(state, form, section) {
    const relevant = state.reports.filter(report => report.form === form &&
      ["Nicht vollständig", "Phasen abgeschlossen"].includes(report.phases[section]));
    const manual = state.manual.includes(taskId(form, section));
    const complete = relevant.some(report => report.phases[section] === "Phasen abgeschlossen");
    const journal = cycleTracker.recordedExposure(state, form, section);
    return { known: manual || journal || relevant.length > 0, manual, journal, complete, reports: relevant };
  }

  function latest(state, section) {
    const completed = report => Object.values(report.tasks || {}).filter(longer.submitted).length;
    return state.reports.filter(report => ["Nicht vollständig", "Phasen abgeschlossen"].includes(report.phases[section]))
      .sort((a, b) => Date.parse(b.start) - Date.parse(a.start) ||
        Number(b.phases[section] === "Phasen abgeschlossen") - Number(a.phases[section] === "Phasen abgeschlossen") ||
        Number(b.end !== "Offen – Zwischenstand") - Number(a.end !== "Offen – Zwischenstand") || completed(b) - completed(a))[0];
  }

  function longCoverage(state, form, section) {
    const reports = state.reports.filter(report => report.form === form && report.phases[section] !== "Nicht gewählt");
    const attempted = reports.filter(report => ["Nicht vollständig", "Phasen abgeschlossen"].includes(report.phases[section]));
    const report = latest({ reports: attempted }, section) || reports.sort((a, b) => Date.parse(b.start) - Date.parse(a.start))[0];
    if (!report) return undefined;
    const keys = longer.layouts[form][report.scope][section];
    return { report, completed: keys.filter(key => longer.submitted(report.tasks[key])).length, total: keys.length };
  }

  function formLabel(report) {
    return forms.includes(report.form) ? `Kurztraining ${report.form}` : report.form;
  }

  function modeLabel(report) {
    const delivery = deliveryLabel(report);
    return (report.mode === "digital" ? "Digital" : "Papiernah") + (delivery ? ` · ${delivery}` : "");
  }

  function deliveryLabel(report) {
    return report.delivery || (report.form === "Papiertraining 1" && report.scope === "Lesen und Hören" ? "Durchführung offen" : "");
  }

  function priorSuggestion(state, section) {
    const latestReport = latest(state, section);
    if (!latestReport) return [];
    return [...new Set(state.reports.filter(report => report.id === latestReport.id && report.form === latestReport.form && report.mode === latestReport.mode && report.materialId === latestReport.materialId)
      .map(report => report.priorities[section]).filter(Boolean))];
  }

  function plan(state) {
    const used = Object.fromEntries(forms.map(form => [form, sections.filter(section => exposure(state, form, section).known).length]));
    const hasComplete = section => state.reports.some(report => report.mode === state.mode && report.phases[section] === "Phasen abgeschlossen" &&
      !(report.form === "Papiertraining 1" && ["Lesen", "Hören"].includes(section) && report.delivery !== "Papier"));
    const result = resultTracker.selected(state);
    const comparison = result && resultTracker.compare(result, state.targets, state.minimumFives);
    const belowTarget = section => comparison?.rows.some(row => row.section === section && row.status === "unter Ziel") || false;
    const cycles = Object.fromEntries(sections.map(section => [section, cycleTracker.forSection(state, section)]));
    const order = [...sections].sort((a, b) => Number(b === state.priority) - Number(a === state.priority) ||
      Number(belowTarget(b)) - Number(belowTarget(a)) || Number(Boolean(cycles[b]?.due)) - Number(Boolean(cycles[a]?.due)) ||
      Number(hasComplete(a)) - Number(hasComplete(b)));
    let remaining = state.minutes;
    const rows = order.map(section => {
      const active = cycles[section];
      const gap = belowTarget(section) ? "Im ausgewählten Ergebnis unter dem Mindestziel. " : "";
      if (active && !active.due) return { section, minutes: 0, cycleId: active.cycle.id,
        goal: active.cycle.goal, reason: `${gap}Nächster Schritt im Lernzyklus ab ${active.availableFrom}.` };
      const cycle = active?.cycle;
      const cycleFields = cycle ? { cycleId: cycle.id, action: cycle.nextAction, goal: cycle.goal } : {};
      if (cycle?.nextAction === "repair") {
        const minutes = cycle.repairMinutes;
        if (minutes > remaining) return { section, minutes: 0, ...cycleFields, reason: `${gap}Reparatur benötigt ${minutes} Minuten. In die nächste Einheit übernehmen.` };
        remaining -= minutes;
        return { section, minutes, ...cycleFields, repair: cycle.repair, reason: gap + "Reparatur durchführen und anschließend den neuen Nachcheck terminieren." };
      }
      const form = forms.filter(form => form !== state.reserve && !exposure(state, form, section).known)
        .sort((a, b) => used[b] - used[a])[0];
      const minutes = budgets[state.mode][sections.indexOf(section)];
      if (!form) return { section, minutes: 0, ...cycleFields, needsMaterial: true, reason: gap + "Kein ungenutzter, unreservierter Kurztraining-Teil erfasst. Neues Material auswählen." };
      if (minutes > remaining) return { section, minutes: 0, ...cycleFields, reason: `${gap}Für einen vollständigen Block sind etwa ${minutes} Minuten nötig. In die nächste Einheit übernehmen.` };
      remaining -= minutes;
      return { section, form, minutes, ...cycleFields, reason: gap + "Vor dem Start prüfen, ob Aufgabe und Quellen noch unbekannt sind." };
    });
    return { rows, used: state.minutes - remaining, remaining };
  }

  function taskUrl(state, row) {
    const params = new URLSearchParams({ form: row.form, mode: state.mode, scope: String(sections.indexOf(row.section)) });
    return "../testdaf-mini-run/index.html?" + params.toString();
  }

  function markdownCell(value) {
    return String(value || "—").replace(/[\r\n]+/g, " ").replaceAll("|", "\\|");
  }

  function handoff(state) {
    state = restoreState(state);
    const schedule = plan(state);
    const lines = ["# TestDaF · Lernplan und Übungsstand", "",
      `- Arbeitsweise · ${state.mode === "digital" ? "Digital" : "Papiernah"}`,
      `- Verlässliche Lernzeit · ${state.minutes} Minuten`, `- Gewählte Priorität · ${state.priority || "Noch offen"}`,
      `- Geplanter Lerntag · ${state.planDate}`,
      `- Reservierte Form · ${state.reserve || "Keine"}`, "",
      "## Persönliches Ziel und eingetragene Prüfungsergebnisse", "",
      `- Zieltermin · ${state.examDate || "Offen"}`,
      `- Zielgrundlage · ${markdownCell(state.targetReference)}`,
      `- Mindestanzahl TDN 5 zusätzlich · ${state.minimumFives}`, "",
      "| Teil | Gewünschtes Mindestniveau | Ausgewähltes berichtetes Ergebnis | Vergleich |", "| --- | --- | --- | --- |"];
    const selected = resultTracker.selected(state);
    const comparison = resultTracker.compare(selected, state.targets, state.minimumFives);
    for (const row of comparison.rows) lines.push(`| ${row.section} | TDN ${row.target} | ${resultTracker.labelLevel(row.level)} | ${row.status} |`);
    if (selected) {
      lines.push("", `Ausgewähltes Ergebnis · ${resultTracker.labelRecord(selected)} · ${resultTracker.evidence[selected.evidence]}.`,
        `Vergleich der eingetragenen Werte · ${comparison.overall}.`, `Dokumentverweis · ${markdownCell(selected.source)}.`);
      if (state.minimumFives) lines.push(`Zusätzlicher TDN-5-Vergleich · ${comparison.fives} eingetragen · ${comparison.distribution}.`);
      if (selected.sectionDates) lines.push(`Prüfungstermine der Teile · ${sections.map(section => `${section} ${selected.sectionDates[section]}`).join(" · ")}.`);
    } else lines.push("", "Noch kein Prüfungsergebnis für die Planung ausgewählt.");
    lines.push("", "Die eingetragenen Werte stammen aus der eigenen Angabe zum jeweiligen Ergebnis. Die Echtheit, Annahme durch eine Hochschule und zukünftige Leistung bleiben gesondert zu prüfen.");
    if (state.resultRecords.length) {
      lines.push("", "| Ergebnisdatensatz | Quelle | Lesen | Hören | Schreiben | Sprechen |", "| --- | --- | --- | --- | --- | --- |");
      for (const record of state.resultRecords) {
        lines.push(`| ${markdownCell(resultTracker.labelRecord(record) + " · " + resultTracker.evidence[record.evidence])} | ${markdownCell(record.source)} | ${sections.map(section => resultTracker.labelLevel(record.levels[section])).join(" | ")} |`);
        if (record.sectionDates) lines.push(`| Prüfungstermine | — | ${sections.map(section => record.sectionDates[section]).join(" | ")} |`);
      }
    }
    lines.push("",
      "## Bisherige Quellen", "", "| Teil | A | B | C |", "| --- | --- | --- | --- |");
    for (const section of sections) {
      const cells = forms.map(form => {
        const status = exposure(state, form, section);
        return [status.complete ? "Phasen abgeschlossen" : status.reports.length ? "Teilweise bearbeitet" : "", status.manual ? "Manuell bekannt" : "", status.journal ? "Im Lernzyklus erfasst" : ""].filter(Boolean).join(" · ") || "Keine Nutzung erfasst";
      });
      lines.push(`| ${section} | ${cells.join(" | ")} |`);
    }
    lines.push("", "Vor dem nächsten Versuch bekannte Gesprächsthemen, Texte, Aufnahmen und Lösungen prüfen. Das Sprechsignal ist in A–C gleich.");
    if (state.reports.some(report => longForms.includes(report.form))) {
      lines.push("", "## Längere Übungsprotokolle", "", "| Teil | Digitaltraining 1 | Papiertraining 1 |", "| --- | --- | --- |");
      for (const section of sections) {
        const cells = longForms.map(form => {
          const result = longCoverage(state, form, section);
          const delivery = result && deliveryLabel(result.report);
          return result ? `${result.completed} von ${result.total} Phasen abgegeben · ${result.report.start.slice(0, 10)}${delivery ? " · " + delivery : ""}` : "Kein Protokoll";
        });
        lines.push(`| ${section} | ${cells.map(markdownCell).join(" | ")} |`);
      }
    }
    lines.push(
      "", "## Letzter dokumentierter Stand", "", "| Teil | Letzter Versuch | Eigener oder Coach-Befund | Selbstpriorität aus Protokoll |", "| --- | --- | --- | --- |");
    for (const section of sections) {
      const report = latest(state, section);
      lines.push(`| ${section} | ${markdownCell(report ? `${formLabel(report)} · ${modeLabel(report)} · ${report.start} · ${report.phases[section]} · ${report.name}` : "Noch kein Protokoll")} | ${markdownCell(state.observations[section])} | ${markdownCell(priorSuggestion(state, section).join(" / "))} |`);
    }
    if (state.cycles.length) {
      lines.push("", "## Lernzyklen, Reparaturen und Nachchecks", "");
      for (const cycle of state.cycles) {
        lines.push(`### ${cycle.section} · ${markdownCell(cycle.goal)}`, "", `- Erster Befund (${cycle.observedOn})${cycle.originalMiniForm ? " · Kurztraining " + cycle.originalMiniForm : ""} · ${markdownCell(cycle.evidence)}`,
          `- Reparaturübung · ${markdownCell(cycle.repair)} · ${cycle.repairMinutes} geplante Minuten`,
          `- Nächster Schritt · ${cycleTracker.actions[cycle.nextAction]} · ${cycle.dueDate || "Termin offen"}`,
          `- Letzte protokollierte Beobachtung · ${cycleTracker.lastObservation(cycle)}`);
        for (const event of cycle.events) lines.push("", ...cycleTracker.eventText(event).map((line, index) => `${index ? "  " : ""}- ${markdownCell(line)}`));
        lines.push("");
      }
      lines.push("Die Bedingungen und Beobachtungen der Nachchecks sind eingetragene lokale Lernbelege. Prüfen Sie die Referenzen im Coaching.");
    }
    lines.push("", "## Nächste Lerneinheit", "", "| Teil | Geplante Aufgabe | Minuten | Nächster Schritt |", "| --- | --- | ---: | --- |");
    for (const row of schedule.rows) {
      const task = row.form ? `Kurztraining ${row.form} · ${row.section}` : row.repair ? `Reparatur · ${row.repair}` : "Offen";
      lines.push(`| ${row.section} | ${markdownCell(task)} | ${row.minutes} | ${markdownCell([row.goal, row.reason].filter(Boolean).join(" · "))} |`);
    }
    lines.push("", `- Geplant · ${schedule.used} Minuten`, `- Verbleibend · ${schedule.remaining} Minuten`, "",
      "Die Zeiten sind Planungswerte. Bestätigen Sie die Frische der Quellen, bewahren Sie den ersten Versuch und getrennte Überarbeitungen auf, und prüfen Sie die Befunde mit dem Coach. Die Protokolle und Originale bleiben separate Dateien.");
    if (state.reports.length) {
      lines.push("", "## Erfasste Protokolle", "", "| Datei | Form und Arbeitsweise | Umfang | Material-ID | Beginn |", "| --- | --- | --- | --- | --- |");
      for (const report of state.reports) lines.push(`| ${markdownCell(report.name)} | ${markdownCell(formLabel(report) + " · " + modeLabel(report))} | ${report.scope} | ${report.materialId || "—"} | ${report.start} |`);
      for (const report of state.reports.filter(report => longForms.includes(report.form))) {
        lines.push("", `- ${markdownCell(report.name)} · Versuchs-ID ${report.id} · ${Object.entries(report.tasks).map(([key, value]) => key + " " + value).join(" · ")}`);
        if (report.reviewed.length) lines.push(`  - Geöffnete Lösungen oder Leitfäden · ${report.reviewed.join(", ")}`);
        if (report.recordings.length) lines.push(`  - Verzeichnete Originalaufnahmen · ${report.recordings.map(markdownCell).join(", ")}`);
      }
    }
    return lines.join("\n") + "\n";
  }

  return { forms, longForms, sections, initial, restoreState, validMinutes, parse, parseFile, mergeReports, validateState, exposure, latest, longCoverage, formLabel, modeLabel, deliveryLabel, priorSuggestion, plan, taskId, taskUrl, handoff };
})();

if (typeof module !== "undefined") module.exports = StudyPlanner;
