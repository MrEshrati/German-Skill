"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const Planner = require("../assets/testdaf-study-planner/planner.js");
const Long = require("../assets/testdaf-study-planner/rehearsals.js");
const RehearsalReports = require("../assets/testdaf-rehearsal-review/reports.js");

const id = "0123456789abcdef";
const start = "2026-11-26T10:00:00.000Z";
const end = "2026-11-26T11:00:00.000Z";
const titles = {
  "Digitaltraining 1": { Lesen: "Leseprotokoll", Hören: "Hörprotokoll", Schreiben: "Schreibprotokoll", Sprechen: "Sprechprotokoll" },
  "Papiertraining 1": { "Lesen und Hören": "Lese- und Hörprotokoll", "Schreiben und Sprechen": "Schreib- und Sprechprotokoll" },
};
function original(format, scope, states, options = {}) {
  const keys = Object.values(Long.layouts[format][scope]).flat();
  const lines = [`# ${format} · ${titles[format][scope]}`, "", `- Versuchs-ID ${options.id || id}`,
    `- Beginn ${start}`, `- Ende ${options.checkpoint ? "Offener Zwischenstand" : end}`];
  if (options.recording) lines.push(`- Aufnahmedatei ${options.recording}`);
  if (options.delivery) lines.push(`- Durchführung · ${options.delivery}`);
  if (!options.legacy) for (const key of keys) lines.push(`- Aufgabenstand · ${key} · ${states[key] || "Nicht begonnen"}`);
  lines.push("", "## Arbeitsbedingungen und Vorwissen", "", options.notes || "Keine Angaben.", "");
  for (const key of keys) {
    if (!states[key] || states[key] === "Nicht begonnen") continue;
    if (states[key] === "Offen") { lines.push(`Aktiv beim Export · ${key}. Die aktuelle Aufgabe bleibt offen.`, ""); continue; }
    lines.push(`## ${key}`, "", `- ${states[key]} · Start ${start} · Ende ${end}`, "");
    if (options.draft && key === keys[0]) lines.push("~~~~", options.draft, "~~~~", "");
  }
  lines.push("## Beobachtete Bedingungen", "", "Keine Angaben.", "", options.review || "");
  return lines.join("\n");
}

const writingReview = ["## Lösungen nach dem Abschnitt geöffnet", "", `- Schreiben-D1 · ${end}`, "",
  "## Schreiben · Selbstbeurteilung nach der Abgabe", "", "### Selbstbeurteilung · Schreiben-D1", "- Priorität für die Überarbeitung · Bedingung und Abwägung"].join("\n");

test("imports a longer report with exact task states, section coverage and self-reported priority", () => {
  const result = Planner.parseFile("writing.md", original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Abgegeben", "Schreiben-D2": "Technischer Ausfall" }, { review: writingReview }));
  assert.deepEqual(result.issues, []);
  const report = result.reports[0];
  assert.equal(report.phases.Schreiben, "Nicht vollständig");
  assert.equal(report.phases.Hören, "Nicht gewählt");
  assert.equal(report.tasks["Schreiben-D2"], "Technischer Ausfall");
  assert.deepEqual(report.reviewed, ["Schreiben-D1"]);
  assert.deepEqual(report.priorities, { Schreiben: "Schreiben-D1 · Bedingung und Abwägung" });
  assert.ok(!Object.hasOwn(report, "text"));
});

test("reads legacy phase records in order and ignores headings within fenced original writing", () => {
  const spoof = ["## Schreiben-D2", "", `- Abgegeben · Start ${start} · Ende ${end}`, "", writingReview].join("\n");
  const result = Planner.parseFile("legacy.md", original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Zeitlimit" }, { legacy: true, draft: spoof }));
  assert.deepEqual(result.issues, []);
  assert.equal(result.reports[0].tasks["Schreiben-D2"], "Nicht begonnen");
  assert.deepEqual(result.reports[0].priorities, {});
  const ambiguous = Planner.parseFile("legacy.md", original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Abgegeben" },
    { legacy: true, notes: `## Schreiben-D1\n\n- Zeitlimit · Start ${start} · Ende ${end}` }));
  assert.match(ambiguous.issues[0], /mehrdeutig/);
});

test("tracks the paper transfer phases and the physical or screen working method separately", () => {
  const text = original("Papiertraining 1", "Lesen und Hören", { "Lesen-Arbeit": "Abgegeben", "Lesen-Antwortbogen": "Zeitlimit", "Hören-P1": "Abgegeben", "Hören-P2": "Offen" },
    { checkpoint: true, delivery: "Bildschirmersatz" });
  const report = Planner.parseFile("paper.md", text).reports[0];
  assert.equal(report.phases.Lesen, "Phasen abgeschlossen");
  assert.equal(report.phases.Hören, "Nicht vollständig");
  assert.equal(report.tasks["Hören-Antwortbogen"], "Nicht begonnen");
  assert.equal(report.delivery, "Bildschirmersatz");
  const state = Planner.initial();
  state.reports.push(report);
  const reading = Planner.longCoverage(state, "Papiertraining 1", "Lesen");
  const listening = Planner.longCoverage(state, "Papiertraining 1", "Hören");
  assert.deepEqual([reading.completed, reading.total, listening.completed, listening.total], [2, 2, 1, 4]);
  state.mode = "paper";
  assert.equal(Planner.plan(state).rows[0].section, "Lesen");
});

test("rejects a malformed new phase header and a final report with an open task", () => {
  const valid = original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Offen" }, { checkpoint: true });
  assert.match(Planner.parseFile("bad.md", valid.replace("- Aufgabenstand · Schreiben-D2", "- Aufgabenstand · Schreiben-D1")).issues[0], /widersprüchlich/);
  assert.match(Planner.parseFile("bad.md", valid.replace("Offener Zwischenstand", end)).issues[0], /offene Aufgabe/);
  const skipped = original("Digitaltraining 1", "Schreiben", { "Schreiben-D2": "Abgegeben" });
  assert.match(Planner.parseFile("bad.md", skipped).issues[0], /Aufgabenfolge/);
});

test("imports a bundle by checking each embedded original and its shared attempt ID", () => {
  const one = RehearsalReports.parse("write.md", original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Abgegeben", "Schreiben-D2": "Zeitlimit" }, { review: writingReview }));
  const recording = `digitaltraining-1-sprechen-${id}-${start.replaceAll(":", "-")}-D1.webm`;
  const two = RehearsalReports.parse("speak.md", original("Digitaltraining 1", "Sprechen", { "Sprechen-D1": "Abgegeben" }, { recording }));
  const attempt = RehearsalReports.group([one, two]).values().next().value;
  const bundled = RehearsalReports.bundle(attempt, new Map([["Schreiben", one], ["Sprechen", two]]), { matched: [recording], missing: [], manual: [], unrelated: [] });
  const result = Planner.parseFile("bundle.md", bundled);
  assert.deepEqual(result.issues, []);
  assert.equal(result.reports.length, 2);
  assert.deepEqual(result.reports.map(report => report.id), [id, id]);
  assert.deepEqual(result.reports[1].recordings, [recording]);
  const mismatched = Planner.parseFile("wrong.md", bundled.replace(`- Versuchs-ID ${id}`, "- Versuchs-ID fedcba9876543210"));
  assert.equal(mismatched.reports.length, 0);
  assert.equal(mismatched.issues.length, 2);
});

test("integrates long coverage without marking short forms exposed, and keeps existing saved states valid", () => {
  const state = Planner.initial();
  const before = JSON.parse(JSON.stringify(state));
  assert.equal(Planner.validateState(before), true);
  const report = Planner.parseFile("write.md", original("Digitaltraining 1", "Schreiben", { "Schreiben-D1": "Zeitlimit", "Schreiben-D2": "Abgegeben" }, { review: writingReview })).reports[0];
  state.reports = Planner.mergeReports(state.reports, [report, report]);
  assert.equal(state.reports.length, 1);
  assert.equal(Planner.validateState(JSON.parse(JSON.stringify(state))), true);
  assert.equal(Planner.exposure(state, "A", "Schreiben").known, false);
  assert.equal(Planner.latest(state, "Schreiben").form, "Digitaltraining 1");
  assert.deepEqual(Planner.priorSuggestion(state, "Schreiben"), ["Schreiben-D1 · Bedingung und Abwägung"]);
  assert.equal(Planner.plan(state).rows.at(-1).section, "Schreiben");
  assert.match(Planner.handoff(state), /Längere Übungsprotokolle[\s\S]*2 von 2 Phasen abgegeben/);
  assert.match(Planner.handoff(state), /Schreiben-D1 Zeitlimit/);
  state.reports[0].phases.Schreiben = "Nicht vollständig";
  assert.equal(Planner.validateState(state), false);
});
