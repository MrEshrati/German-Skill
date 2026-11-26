"use strict";

const LongStudyReports = (() => {
  const reports = typeof module !== "undefined" ? require("../testdaf-rehearsal-review/reports.js") : RehearsalReports;
  const sections = ["Lesen", "Hören", "Schreiben", "Sprechen"];
  const tasks = (section, prefix, length) => Array.from({ length }, (_, index) => `${section}-${prefix}${index + 1}`);
  const layouts = {
    "Digitaltraining 1": Object.fromEntries(sections.map((section, index) => [section, { [section]: tasks(section, "D", index === 2 ? 2 : 7) }])),
    "Papiertraining 1": {
      "Lesen und Hören": { Lesen: ["Lesen-Arbeit", "Lesen-Antwortbogen"], Hören: [...tasks("Hören", "P", 3), "Hören-Antwortbogen"] },
      "Schreiben und Sprechen": { Schreiben: ["Schreiben"], Sprechen: tasks("Sprechen", "P", 7) },
    },
  };
  const outcomes = ["Nicht begonnen", "Offen", "Abgegeben", "Zeitlimit", "Abgebrochen", "Technischer Ausfall"];
  const submitted = value => ["Abgegeben", "Zeitlimit"].includes(value);
  const keysFor = (format, scope) => Object.values(layouts[format]?.[scope] || {}).flat();

  function validTaskOrder(states, expected) {
    let terminal = false;
    for (const key of expected) {
      const state = states[key];
      if (terminal && state !== "Nicht begonnen") return false;
      if (["Nicht begonnen", "Offen", "Abgebrochen"].includes(state)) terminal = true;
    }
    return true;
  }

  function reviewable(format, scope, states) {
    if (scope !== "Lesen und Hören") return keysFor(format, scope).filter(key => submitted(states[key]));
    const listening = tasks("Hören", "P", 3).filter(key => submitted(states[key]) && submitted(states["Hören-Antwortbogen"]));
    const reading = submitted(states["Lesen-Arbeit"]) && submitted(states["Lesen-Antwortbogen"]);
    return reading ? [...listening, "Lesen-1", "Lesen-2", "Lesen-3"] : listening;
  }

  function outsideFences(lines) {
    let fence = "";
    return lines.map(line => {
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
  }

  function derivedPhases(format, scope, states) {
    return Object.fromEntries(sections.map(section => {
      const keys = layouts[format][scope][section];
      if (!keys) return [section, "Nicht gewählt"];
      const values = keys.map(key => states[key]);
      return [section, values.every(submitted) ? "Phasen abgeschlossen" :
        values.some(value => value !== "Nicht begonnen") ? "Nicht vollständig" : "Nicht begonnen"];
    }));
  }

  function stateFromHeader(header, expected) {
    const rows = header.filter(line => line.startsWith("- Aufgabenstand · "));
    if (!rows.length) return null;
    const pairs = rows.map(line => line.slice("- Aufgabenstand · ".length).split(" · "));
    if (pairs.length !== expected.length || pairs.some((pair, index) => pair.length !== 2 || pair[0] !== expected[index] || !outcomes.includes(pair[1]))) {
      throw new Error("Aufgabenübersicht ist unvollständig oder widersprüchlich.");
    }
    return Object.fromEntries(pairs);
  }

  function legacyStates(body, expected) {
    const states = Object.fromEntries(expected.map(key => [key, "Nicht begonnen"]));
    const observedEnd = body.indexOf("## Beobachtete Bedingungen");
    if (observedEnd < 0 || body.lastIndexOf("## Beobachtete Bedingungen") !== observedEnd) throw new Error("Berichtsgrenzen sind mehrdeutig.");
    let cursor = 0;
    for (let index = 0; index < observedEnd; index++) {
      let key = body[index].startsWith("## ") ? body[index].slice(3) : "";
      let outcome;
      if (expected.includes(key)) {
        outcome = body[index + 2]?.match(/^- (Abgegeben|Zeitlimit|Abgebrochen|Technischer Ausfall) · Start (?:–|[0-9TZ.:+-]+) · Ende (?:–|[0-9TZ.:+-]+)$/)?.[1];
      } else {
        key = body[index].match(/^Aktiv beim Export · (.+)\. Die aktuelle Aufgabe bleibt offen\.$/)?.[1];
        if (expected.includes(key)) outcome = "Offen";
      }
      if (!outcome) continue;
      if (expected[cursor] !== key) throw new Error("Aufgabenfolge ist mehrdeutig oder unvollständig.");
      states[key] = outcome;
      cursor++;
    }
    return states;
  }

  function reviewEvidence(body, states) {
    const priorities = {};
    const bySection = { Schreiben: [], Sprechen: [] };
    const reviewed = [];
    const exposure = body.indexOf("## Lösungen nach dem Abschnitt geöffnet");
    if (exposure >= 0 && exposure === body.lastIndexOf("## Lösungen nach dem Abschnitt geöffnet")) {
      for (const line of body.slice(exposure + 1)) {
        if (line.startsWith("## ")) break;
        const key = line.match(/^- (.+) · [0-9T:.\-]+Z$/)?.[1];
        if (key) reviewed.push(key);
      }
    }
    for (const section of ["Schreiben", "Sprechen"]) {
      const start = body.indexOf(`## ${section} · Selbstbeurteilung nach der Abgabe`);
      if (start < 0 || start !== body.lastIndexOf(`## ${section} · Selbstbeurteilung nach der Abgabe`)) continue;
      let key;
      for (const line of body.slice(start + 1)) {
        if (line.startsWith("## ")) break;
        if (line.startsWith("### Selbstbeurteilung · ")) key = line.slice("### Selbstbeurteilung · ".length);
        const choice = line.match(/^- Priorität für die (?:Überarbeitung|nächste Übung) · (.+)$/)?.[1];
        if (key && (key === section || key.startsWith(section + "-")) && submitted(states[key]) && reviewed.includes(key) && choice && choice !== "Noch offen") {
          bySection[section].push(`${key} · ${choice}`);
        }
      }
      if (bySection[section].length) priorities[section] = [...new Set(bySection[section])].join(" / ");
    }
    return { priorities, reviewed: [...new Set(reviewed)] };
  }

  function parseOne(name, text) {
    const report = reports.parse(name, text);
    if (report.issue) return report;
    const expected = keysFor(report.format, report.section);
    if (!expected.length || !Number.isFinite(Date.parse(report.start)) ||
        (!report.checkpoint && (!Number.isFinite(Date.parse(report.end)) || Date.parse(report.end) < Date.parse(report.start)))) {
      return { name, issue: "Protokollkopf unvollständig." };
    }
    const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/);
    const conditions = lines.indexOf("## Arbeitsbedingungen und Vorwissen");
    const body = outsideFences(lines.slice(conditions + 1));
    try {
      const states = stateFromHeader(lines.slice(5, conditions), expected) || legacyStates(body, expected);
      if (!validTaskOrder(states, expected)) throw new Error("Aufgabenfolge ist widersprüchlich.");
      if (!report.checkpoint && Object.values(states).includes("Offen")) throw new Error("Ein Abschlussprotokoll enthält eine offene Aufgabe.");
      const phases = derivedPhases(report.format, report.section, states);
      const observed = body.indexOf("## Beobachtete Bedingungen");
      const { priorities, reviewed } = observed < 0 || observed !== body.lastIndexOf("## Beobachtete Bedingungen")
        ? { priorities: {}, reviewed: [] } : reviewEvidence(body.slice(observed + 1), states);
      const allowedReviewIds = reviewable(report.format, report.section, states);
      const delivery = lines.slice(5, conditions).find(line => line.startsWith("- Durchführung · "))?.slice("- Durchführung · ".length) || "";
      return { name, id: report.id, form: report.format, mode: report.format === "Digitaltraining 1" ? "digital" : "paper",
        scope: report.section, start: report.start, end: report.checkpoint ? "Offen – Zwischenstand" : report.end,
        phases, priorities, tasks: states, reviewed: reviewed.filter(key => allowedReviewIds.includes(key)), recordings: report.recordings, delivery };
    } catch (error) {
      return { name, issue: error.message };
    }
  }

  function parseBundle(name, text) {
    const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/);
    const format = lines[0].match(/^# Sammelprotokoll · (Digitaltraining 1|Papiertraining 1)$/)?.[1];
    const id = lines[2]?.match(/^- Versuchs-ID ([a-f0-9]{16})$/)?.[1];
    if (!format || !id) return { reports: [], issues: [`${name} · Sammelprotokollkopf unvollständig.`] };
    const entries = [];
    const issues = [];
    for (let index = 3; index < lines.length; index++) {
      if (/^~{3,}$/.test(lines[index])) {
        const end = lines.indexOf(lines[index], index + 1);
        if (end < 0) break;
        index = end;
        continue;
      }
      const scope = lines[index].match(/^## Originalprotokoll · (.+)$/)?.[1];
      if (!scope || !layouts[format][scope]) continue;
      const fence = lines[index + 2];
      const end = /^~{3,}$/.test(fence) ? lines.indexOf(fence, index + 3) : -1;
      if (end < 0) { issues.push(`${name} · Originalprotokoll ${scope} fehlt.`); continue; }
      const report = parseOne(`${name} · ${scope}`, lines.slice(index + 3, end).join("\n"));
      if (report.issue || report.form !== format || report.id !== id || report.scope !== scope) {
        issues.push(`${name} · ${scope}: ${report.issue || "Versuch oder Teil stimmt nicht überein."}`);
      } else {
        entries.push(report);
      }
      index = end;
    }
    const unique = entries.filter(report => entries.filter(other => other.scope === report.scope).length === 1);
    if (unique.length !== entries.length) issues.push(`${name} · Mehrere Originalprotokolle für denselben Teil.`);
    if (!unique.length && !issues.length) issues.push(`${name} · Kein Originalprotokoll gefunden.`);
    return { reports: unique, issues };
  }

  function parse(name, text) {
    if (/^\uFEFF?# Sammelprotokoll · /.test(text)) return parseBundle(name, text);
    const report = parseOne(name, text);
    return report.issue ? { reports: [], issues: [`${name} · ${report.issue}`] } : { reports: [report], issues: [] };
  }

  function validate(report) {
    const expected = keysFor(report.form, report.scope);
    if (!expected.length || !/^[a-f0-9]{16}$/.test(report.id) || report.mode !== (report.form === "Digitaltraining 1" ? "digital" : "paper") ||
        !report.tasks || !expected.every(key => outcomes.includes(report.tasks[key])) || Object.keys(report.tasks).length !== expected.length ||
        !Array.isArray(report.reviewed) || !report.reviewed.every(key => typeof key === "string") ||
        !validTaskOrder(report.tasks, expected) || !report.reviewed.every(key => reviewable(report.form, report.scope, report.tasks).includes(key)) ||
        !Array.isArray(report.recordings) || !report.recordings.every(name => typeof name === "string") ||
        typeof report.delivery !== "string" || (report.end !== "Offen – Zwischenstand" && Object.values(report.tasks).includes("Offen"))) return false;
    const derived = derivedPhases(report.form, report.scope, report.tasks);
    return sections.every(section => derived[section] === report.phases[section]);
  }

  return { layouts, parse, validate, submitted };
})();

if (typeof module !== "undefined") module.exports = LongStudyReports;
