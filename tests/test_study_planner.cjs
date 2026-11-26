"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const Planner = require("../assets/testdaf-study-planner/planner.js");
const phases = ["Nicht gewählt", "Nicht gewählt", "Phasen abgeschlossen", "Nicht gewählt"];

function sample({ form = "A", mode = "Digital", scope = "Schreiben", status = phases,
  time = "2026-11-26T12:00:00.000Z", end = "2026-11-26T12:15:00.000Z", notes = "Keine Angaben.",
  writing = "Erste Antwort.", review = "", material = "0ca1d1732549" } = {}) {
  return ["# TestDaF Kurztraining · Protokoll", "", `- Versuchs-ID ${time.replaceAll(":", "-")}`,
    `- Original-Kurzübung ${form} · ${mode}`, `- Übungsumfang ${scope}`, `- Material-ID ${material}`,
    `- Beginn ${time}`, `- Ende ${end}`, "", "## Hilfsmittel, Anpassungen und Vorwissen", "", notes, "", "## Phasenübersicht", "",
    ...Planner.sections.map((section, i) => `- ${section} · ${status[i]}`), "", "## Schreiben · Aufgabe", "", "~~~~", writing, "~~~~", "",
    "## Dateien und tatsächliche Bedingungen", "", "Keine Angaben.", "", review, "", "## Für die Rückmeldung", "", "Bitte besprich den ersten Versuch."].join("\n");
}

const review = ["## Schreiben und Sprechen · Selbstbeurteilung nach der Abgabe", "", "### Selbstbeurteilung · Schreiben",
  "- Anzahl und Anteil vergleichen · Nacharbeiten", "- Priorität für die nächste Übung · Anzahl und Anteil vergleichen"].join("\n");

test("imports focused reports and retains learner priorities separately from phase completion", () => {
  const report = Planner.parse("writing.md", sample({ review }));
  assert.equal(report.issue, undefined);
  assert.equal(report.scope, "Schreiben");
  assert.equal(report.phases.Lesen, "Nicht gewählt");
  assert.equal(report.phases.Schreiben, "Phasen abgeschlossen");
  assert.deepEqual(report.priorities, { Schreiben: "Anzahl und Anteil vergleichen" });
  assert.ok(!Object.hasOwn(report, "text"));
});

test("rejects ambiguous summaries and inconsistent scope; ignores priorities in the learner's fenced draft", () => {
  const spoof = Planner.parse("draft.md", sample({ writing: review }));
  assert.deepEqual(spoof.priorities, {});
  const duplicate = ["## Phasenübersicht", "", ...Planner.sections.map((section, i) => `- ${section} · ${phases[i]}`)].join("\n");
  assert.match(Planner.parse("ambiguous.md", sample({ notes: duplicate })).issue, /mehrdeutig/);
  assert.match(Planner.parse("mismatch.md", sample({ scope: "Lesen" })).issue, /stimmen nicht überein/);
  assert.match(Planner.parse("other.md", "# Digitaltraining 1 · Leseprotokoll").issue, /Protokollkopf/);
});

test("tracks partial and finished exposures across modes and material versions, and deduplicates exact reports", () => {
  const state = Planner.initial();
  const ready = Planner.parse("checkpoint.md", sample({ form: "B", mode: "Papiernah", scope: "Hören",
    status: ["Nicht gewählt", "Nicht vollständig", "Nicht gewählt", "Nicht gewählt"], end: "Offen – Zwischenstand", material: "123456789abc" }));
  const full = Planner.parse("writing.md", sample({ review }));
  state.reports = Planner.mergeReports([], [ready, full, full]);
  assert.equal(state.reports.length, 2);
  assert.equal(Planner.exposure(state, "B", "Hören").known, true);
  assert.equal(Planner.exposure(state, "B", "Hören").complete, false);
  assert.equal(Planner.exposure(state, "B", "Lesen").known, false);
  assert.equal(Planner.exposure(state, "A", "Schreiben").complete, true);
  state.manual.push("C-Sprechen");
  assert.equal(Planner.exposure(state, "C", "Sprechen").known, true);
  assert.deepEqual(Planner.priorSuggestion(state, "Schreiben"), ["Anzahl und Anteil vergleichen"]);
});

test("schedules the chosen priority inside the budget and reserves a form across every section", () => {
  const state = Planner.initial();
  state.reports = [Planner.parse("writing.md", sample())];
  state.mode = "paper";
  state.priority = "Schreiben";
  state.reserve = "C";
  state.minutes = 20;
  const result = Planner.plan(state);
  assert.equal(result.rows.length, 4);
  assert.deepEqual(result.rows[0], { section: "Schreiben", form: "B", minutes: 20, reason: "Vor dem Start prüfen, ob Aufgabe und Quellen noch unbekannt sind." });
  assert.equal(result.used, 20);
  assert.equal(result.remaining, 0);
  assert.ok(result.rows.slice(1).every(row => row.minutes === 0));
  assert.equal(Planner.taskUrl(state, result.rows[0]), "../testdaf-mini-run/index.html?form=B&mode=paper&scope=2");
});

test("prefers partly familiar forms for other sections and leaves exhausted or insufficient tasks visible", () => {
  const state = Planner.initial();
  state.manual.push("A-Lesen", "A-Hören", "B-Hören", "C-Hören");
  const result = Planner.plan(state);
  assert.equal(result.rows.find(row => row.section === "Schreiben").form, "A");
  assert.equal(result.rows.find(row => row.section === "Hören").needsMaterial, true);
  assert.ok(result.used <= state.minutes);
  state.minutes = 0;
  assert.equal(Planner.plan(state).used, 0);
  assert.equal(Planner.plan(state).rows.length, 4);
});

test("counts exposure across formats while ordering missing completed phases in the selected format", () => {
  const state = Planner.initial();
  state.reports = [Planner.parse("digital.md", sample({ scope: "Lesen", status: ["Phasen abgeschlossen", "Nicht gewählt", "Nicht gewählt", "Nicht gewählt"] })),
    Planner.parse("paper.md", sample({ form: "B", mode: "Papiernah", scope: "Hören", status: ["Nicht gewählt", "Phasen abgeschlossen", "Nicht gewählt", "Nicht gewählt"] }))];
  state.mode = "paper";
  assert.deepEqual(Planner.plan(state).rows.map(row => row.section), ["Lesen", "Schreiben", "Sprechen", "Hören"]);
  assert.equal(Planner.exposure(state, "A", "Lesen").known, true);
  assert.notEqual(Planner.plan(state).rows[0].form, "A");
});

test("round-trips the saved study state and prepares a handoff without treating practice as a score", () => {
  const state = Planner.initial();
  state.reports = [Planner.parse("writing.md", sample({ review }))];
  state.observations.Schreiben = "Basis fehlt | Text prüfen";
  state.manual.push("B-Sprechen");
  state.reserve = "C";
  const restored = JSON.parse(JSON.stringify(state));
  assert.equal(Planner.validateState(restored), true);
  assert.equal(Planner.validateState({ ...restored, minutes: -1 }), false);
  assert.equal(Planner.validateState({ ...restored, manual: ["X-Lesen"] }), false);
  assert.equal(Planner.validateState({ ...restored, reports: [{}] }), false);
  const text = Planner.handoff(restored);
  assert.match(text, /Basis fehlt \\\| Text prüfen/);
  assert.match(text, /Anzahl und Anteil vergleichen/);
  assert.match(text, /writing\.md/);
  assert.match(text, /Reservierte Form · C/);
  assert.match(text, /Manuell bekannt/);
  assert.match(text, /Geplant · \d+ Minuten/);
});
