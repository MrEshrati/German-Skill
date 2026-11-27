"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const Cycles = require("../assets/testdaf-study-planner/cycles.js");
const Planner = require("../assets/testdaf-study-planner/planner.js");

const asOf = "2026-11-27";
function cycle(extra = {}) {
  return { id: "0123456789abcdef", section: "Schreiben", observedOn: "2026-11-23", originalMiniForm: "A",
    goal: "Anzahl und Anteil unterscheiden", evidence: "Form A, erste Fassung: Die Quote wurde ohne Bezugsgruppe genannt.",
    repair: "Zwei Vergleichssätze mit Bezugsgrößen schreiben.", repairMinutes: 7, nextAction: "repair", dueDate: "", events: [], ...extra };
}
function repair(extra = {}) {
  return { kind: "repair", date: "2026-11-24", minutes: 6, note: "Zwei Sätze mit Hilfe des Coachs überarbeitet.",
    task: "", artifact: "", conditions: "", freshness: "", outcome: "", miniForm: "", ...extra };
}
function check(extra = {}) {
  return { kind: "check", date: "2026-11-26", minutes: 18, note: "Beide Bezugsgruppen genannt.", task: "Kurztraining B Schreiben",
    artifact: "B-Ersttext.md, Absatz 1", conditions: "Digital, ohne Hilfe, neue Tabelle", freshness: "independent", outcome: "observed", miniForm: "B", ...extra };
}

test("requires a grounded initial repair, dated actual observations and a reference for observed checks", () => {
  assert.equal(Cycles.checkCycle(cycle(), asOf), "");
  assert.ok(Cycles.checkCycle(cycle({ evidence: "" }), asOf));
  assert.ok(Cycles.checkCycle(cycle({ observedOn: "2026-11-28" }), asOf));
  assert.ok(Cycles.checkCycle(cycle({ repairMinutes: 0 }), asOf));
  assert.equal(Cycles.checkEvent(repair({ minutes: null }), "2026-11-23", asOf), "");
  assert.ok(Cycles.checkEvent(check({ artifact: "" }), "2026-11-24", asOf));
  assert.equal(Cycles.checkEvent(check({ artifact: "", outcome: "unobserved", freshness: "unknown", note: "Antwortdatei fehlt." }), "2026-11-24", asOf), "");
  assert.ok(Cycles.checkEvent(check({ date: "2026-11-23" }), "2026-11-24", asOf));
});

test("schedules a due repair with its own budget and preserves all four sections", () => {
  const state = Planner.initial();
  state.cycles = [cycle()];
  state.planDate = asOf;
  state.minutes = 20;
  const plan = Planner.plan(state);
  assert.equal(plan.rows.length, 4);
  const first = plan.rows[0];
  assert.equal(first.section, "Schreiben");
  assert.equal(first.action, "repair");
  assert.equal(first.minutes, 7);
  assert.equal(first.form, undefined);
  assert.equal(first.repair, state.cycles[0].repair);
  assert.equal(plan.used, 19);
  assert.equal(plan.remaining, 1);
  state.minutes = 6;
  assert.equal(Planner.plan(state).rows[0].minutes, 0);
});

test("waits until the planned date and selects fresh material for a later check without opening reserved forms", () => {
  const state = Planner.initial();
  state.reserve = "C";
  state.cycles = [cycle({ nextAction: "check", dueDate: "2026-11-26", events: [repair()] })];
  state.minutes = 20;
  state.planDate = "2026-11-25";
  let writing = Planner.plan(state).rows.find(row => row.section === "Schreiben");
  assert.equal(writing.minutes, 0);
  assert.match(writing.reason, /ab 2026-11-26/);
  state.planDate = "2026-11-26";
  writing = Planner.plan(state).rows[0];
  assert.equal(writing.action, "check");
  assert.equal(writing.form, "B");
  assert.equal(Planner.exposure(state, "A", "Schreiben").journal, true);
  assert.equal(writing.minutes, 20);
});

test("retains completed repair and unsuccessful or familiar checks without treating them as independent gain", () => {
  const familiar = check({ miniForm: "A", task: "Kurztraining A Schreiben", freshness: "familiar" });
  const repeated = cycle({ nextAction: "check", events: [repair(), familiar] });
  assert.equal(Cycles.checkCycle(repeated, asOf), "");
  assert.match(Cycles.lastObservation(repeated), /Bekannte Aufgabe oder mit Hilfe/);
  assert.match(Cycles.checkCycle({ ...repeated, events: [repair(), { ...familiar, freshness: "independent" }] }, asOf), /bereits bekannt/);
  const state = Planner.initial();
  state.cycles = [cycle({ nextAction: "check", dueDate: "2026-11-27", events: [repair(), check()] })];
  state.planDate = asOf;
  state.reserve = "C";
  assert.equal(Planner.exposure(state, "B", "Schreiben").known, true);
  assert.equal(Planner.plan(state).rows[0].needsMaterial, true);
  assert.match(Planner.handoff(state), /Zielhandlung beobachtet · Nach eigener Angabe neu und selbstständig/);
  assert.match(Planner.handoff(state), /B-Ersttext\.md, Absatz 1/);
  assert.match(Planner.handoff(state), /Im Lernzyklus erfasst/);
});

test("pauses a cycle explicitly, selects another due one and retains its history", () => {
  const state = Planner.initial();
  state.planDate = asOf;
  state.cycles = [cycle({ nextAction: "paused", events: [repair(), check()] }),
    cycle({ id: "fedcba9876543210", goal: "Zahlen richtig zuordnen", dueDate: "2026-11-27", originalMiniForm: "C" })];
  assert.equal(Cycles.checkCycle(state.cycles[0], asOf), "");
  assert.ok(Cycles.checkSchedule("paused", "2026-12-01"));
  assert.equal(Planner.plan(state).rows[0].cycleId, "fedcba9876543210");
  assert.equal(state.cycles[0].events.length, 2);
});

test("uses the current revised repair while retaining the initial observation and all actual events", () => {
  const state = Planner.initial();
  state.planDate = asOf;
  state.cycles = [cycle({ events: [repair(), check({ outcome: "needsWork", note: "Zweite Bezugsgruppe fehlt weiterhin." })],
    nextAction: "repair", repair: "Zweite Bezugsgruppe gezielt ergänzen.", repairMinutes: 4 })];
  assert.equal(Cycles.checkCycle(state.cycles[0], asOf), "");
  assert.equal(Planner.plan(state).rows[0].repair, "Zweite Bezugsgruppe gezielt ergänzen.");
  assert.equal(Planner.plan(state).rows[0].minutes, 4);
  const handoff = Planner.handoff(state);
  assert.match(handoff, /Quote wurde ohne Bezugsgruppe genannt/);
  assert.match(handoff, /Zwei Sätze mit Hilfe des Coachs überarbeitet/);
  assert.match(handoff, /Zweite Bezugsgruppe fehlt weiterhin/);
});

test("does not schedule a next step before its latest actual evidence even with an earlier or unset due date", () => {
  const state = Planner.initial();
  state.planDate = "2026-11-25";
  state.cycles = [cycle({ nextAction: "repair", events: [repair(), check()], dueDate: "" })];
  for (const dueDate of ["", "2026-11-23"]) {
    state.cycles[0].dueDate = dueDate;
    const row = Planner.plan(state).rows.find(row => row.section === "Schreiben");
    assert.equal(row.minutes, 0);
    assert.match(row.reason, /ab 2026-11-26/);
  }
  state.cycles.push(cycle({ id: "fedcba9876543210", dueDate: "2026-11-25" }));
  assert.equal(Planner.plan(state).rows[0].cycleId, "fedcba9876543210");
});

test("restores older saved data and rejects invalid or duplicate learning cycles", () => {
  const old = Planner.initial();
  delete old.cycles;
  delete old.planDate;
  assert.equal(Planner.validateState(old), true);
  assert.deepEqual(Planner.restoreState(old).cycles, []);
  const state = Planner.restoreState(old);
  state.cycles.push(cycle({ nextAction: "check", events: [repair(), check()] }));
  assert.equal(Planner.validateState(JSON.parse(JSON.stringify(state))), true);
  assert.equal(Planner.validateState({ ...state, planDate: "bad" }), false);
  assert.equal(Planner.validateState({ ...state, cycles: [state.cycles[0], state.cycles[0]] }), false);
  assert.equal(Planner.validateState({ ...state, cycles: [cycle({ nextAction: "paused", dueDate: "2026-11-28" })] }), false);
});
