"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const Results = require("../assets/testdaf-study-planner/results.js");
const Planner = require("../assets/testdaf-study-planner/planner.js");

const asOf = "2026-11-26";
const profile = values => Object.fromEntries(Results.sections.map((section, index) => [section, values[index]]));
function record(values, extra = {}) {
  return { id: "0123456789abcdef", format: "digital", kind: "single", evidence: "learner", date: "2026-10-01", source: "",
    levels: profile(values), sectionDates: null, ...extra };
}

test("compares the four minima independently and supports higher named and unordered targets", () => {
  const state = Results.defaults();
  const failed = Results.compare(record([5, 5, 5, 3]), state.targets, 0);
  assert.equal(failed.overall, "unter Ziel");
  assert.deepEqual(failed.rows.map(row => row.status), ["Ziel erreicht", "Ziel erreicht", "Ziel erreicht", "unter Ziel"]);
  assert.equal(Results.compare(record([4, 4, 4, 4]), state.targets, 0).overall, "Ziel erreicht");
  assert.equal(Results.compare(record([4, 4, 4, 4]), { ...state.targets, Schreiben: 5 }, 0).overall, "unter Ziel");
  assert.equal(Results.compare(record([5, 4, 5, 4]), state.targets, 2).overall, "Ziel erreicht");
  assert.equal(Results.compare(record([4, 4, 5, 4]), state.targets, 2).distribution, "unter Ziel");
});

test("distinguishes missing values from the undifferentiated below-TDN3 category and incomplete distribution", () => {
  const { targets } = Results.defaults();
  assert.equal(Results.compare(record([4, 5, 4, null]), targets, 0).overall, "offen");
  assert.equal(Results.compare(record([4, 5, 4, null]), targets, 2).distribution, "offen");
  assert.equal(Results.compare(record([4, 5, 4, null]), targets, 3).overall, "unter Ziel");
  const partialFailure = Results.compare(record(["<3", null, 5, 4]), targets, 0);
  assert.equal(partialFailure.overall, "unter Ziel");
  assert.equal(partialFailure.rows[1].status, "offen");
  assert.equal(Results.labelLevel("<3"), "Unter TDN 3");
  assert.equal(Results.labelLevel(null), "Ausstehend");
  assert.ok(Results.checkRecord(record([2, 4, 4, 4]), asOf));
  assert.ok(Results.checkRecord(record([10, 12, 15, 20]), asOf));
  assert.ok(Results.checkRecord(record([null, null, null, null]), asOf));
});

test("validates declared personal references and dates while retaining a learner-reported profile", () => {
  assert.equal(Results.checkRecord(record([4, 4, 4, 4], { date: "" }), asOf), "");
  assert.ok(Results.checkRecord(record([4, 4, 4, 4], { evidence: "report" }), asOf));
  assert.ok(Results.checkRecord(record([4, 4, 4, 4], { evidence: "certificate", source: "https://www.testdaf.de/de/teilnehmende/mein-testdaf/faq/faq-ergebnisse-und-zertifikat/" }), asOf));
  assert.equal(Results.checkRecord(record([4, 4, 4, 4], { evidence: "report", source: "Ergebnis.pdf" }), asOf), "");
  assert.ok(Results.checkRecord(record([4, 4, 4, 4], { date: "2026-11-27" }), asOf));
  assert.ok(Results.checkRecord(record([4, 4, 4, 4], { date: "2026-02-30" }), asOf));
});

test("records official partial and issued combined profiles without constructing them from other results", () => {
  const partial = record([4, null, 5, 4], { kind: "partial", source: "Teilzeugnis.pdf", evidence: "certificate" });
  assert.equal(Results.checkRecord(partial, asOf), "");
  assert.ok(Results.checkRecord({ ...partial, levels: profile([4, 4, 5, 4]) }, asOf));
  const combined = record([4, 5, 4, 5], { kind: "combined", evidence: "certificate", source: "Kombiniert.pdf", date: "2026-10-28",
    sectionDates: profile(["2026-07-10", "2026-08-12", "2026-07-10", "2026-08-12"]) });
  assert.equal(Results.checkRecord(combined, asOf), "");
  assert.ok(Results.checkRecord({ ...combined, format: "paper" }, asOf));
  assert.ok(Results.checkRecord({ ...combined, evidence: "learner" }, asOf));
  assert.ok(Results.checkRecord({ ...combined, date: "2026-04-01" }, asOf));
  assert.ok(Results.checkRecord({ ...combined, sectionDates: profile(["2025-10-31", "2026-08-12", "2026-07-10", "2026-08-12"]) }, asOf));
  assert.ok(Results.checkRecord({ ...combined, sectionDates: profile(Array(4).fill("2026-07-10")) }, asOf));
  assert.match(Results.checkRecord({ ...combined, sectionDates: profile(["2025-11-30", "2026-06-30", "2026-07-10", "2026-08-12"]) }, asOf), /zu weit auseinander/);
});

test("prioritises selected result gaps after an explicit priority and leaves unselected records separate", () => {
  const state = Planner.initial();
  state.resultRecords = [record([5, 5, 5, 3]), record([3, 4, 4, 5], { id: "fedcba9876543210" })];
  state.selectedResultId = state.resultRecords[0].id;
  state.minutes = 10;
  const first = Planner.plan(state).rows[0];
  assert.equal(first.section, "Sprechen");
  assert.equal(first.minutes, 10);
  assert.match(first.reason, /unter dem Mindestziel/);
  state.selectedResultId = state.resultRecords[1].id;
  assert.equal(Planner.plan(state).rows[0].section, "Lesen");
  state.priority = "Hören";
  assert.equal(Planner.plan(state).rows[0].section, "Hören");
  state.priority = "";
  state.selectedResultId = "";
  assert.equal(Planner.plan(state).rows[0].section, "Lesen");
});

test("preserves older study states and exports targets, selected values and each result separately", () => {
  const state = Planner.initial();
  const old = { ...state };
  for (const key of Object.keys(Results.defaults())) delete old[key];
  assert.equal(Planner.validateState(old), true);
  assert.deepEqual(Planner.restoreState(old).targets, profile([4, 4, 4, 4]));
  state.targets.Sprechen = 5;
  state.minimumFives = 2;
  state.examDate = "2027-02-01";
  state.targetReference = "Studiengang X, Vorgabe prüfen";
  state.resultRecords = [record([4, 5, 4, 3]), record([5, 4, 4, 5], { id: "fedcba9876543210", format: "paper", date: "2026-10-15" })];
  state.selectedResultId = state.resultRecords[0].id;
  const restored = JSON.parse(JSON.stringify(state));
  assert.equal(Planner.validateState(restored), true);
  assert.equal(Planner.validateState({ ...restored, selectedResultId: "wrong" }), false);
  assert.equal(Planner.validateState({ ...restored, targets: profile([4, 4, 4, 6]) }), false);
  assert.match(Planner.handoff(restored), /Sprechen \| TDN 5 \| TDN 3 \| unter Ziel/);
  assert.match(Planner.handoff(restored), /Zieltermin · 2027-02-01/);
  assert.match(Planner.handoff(restored), /2026-10-15 · Papierbasiert/);
  assert.match(Planner.handoff(restored), /Zusätzlicher TDN-5-Vergleich · 1 eingetragen · unter Ziel/);
});
