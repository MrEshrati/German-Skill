"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { runInNewContext } = require("node:vm");
const { available, guideFor, newReview, describe } = require("../assets/testdaf-mini-run/productive-review.js");

function localData(file, name) {
  const window = {};
  const source = readFileSync(join(__dirname, "..", "assets", "testdaf-mini-run", file), "utf8");
  runInNewContext(source, { window });
  return JSON.parse(JSON.stringify(window[name]));
}
const forms = localData("forms.js", "MINI_FORMS");
const guides = localData("productive-guide.js", "MINI_PRODUCTIVE_GUIDE");
const form = forms.C;
const submitted = (section, label, answer) => ({ section, label, outcome: "Abgegeben", answer });
const played = (label, track) => ({ section: 3, label, track, outcome: "Wiedergabe beendet", playStarts: [1], playEnds: [2] });
function attempt(mode = "digital") {
  return { mode, end: "2026-11-26T10:00:00.000Z", finished: new Set([2, 3]), captureMethod: "Browser",
    recording: { blob: { size: 1024 } }, log: [submitted(2, "Schreiben · Aufgabe", mode === "digital" ? "Erste Fassung." : undefined),
      played("Sprechen · Beitrag", form.speaking.track), played("Sprechen · Signal", form.speaking.cue), submitted(3, "Sprechen · Antwortzeit")] };
}

test("only exposes completed productive tasks after the attempt ends", () => {
  const run = attempt();
  assert.deepEqual(available({ ...run, end: undefined }, form), []);
  assert.deepEqual(available(run, form).map(entry => entry.section), ["Schreiben", "Sprechen"]);
  assert.deepEqual(available({ ...run, finished: new Set([3]) }, form).map(entry => entry.section), ["Sprechen"]);
  assert.deepEqual(available({ ...run, log: run.log.slice(1) }, form).map(entry => entry.section), ["Sprechen"]);
  assert.equal(available(attempt("paper"), form)[0].paper, true);
});

test("speaking requires the exact delivered source, cue and valid original audio", () => {
  for (const update of [
    run => { run.log[1].track = forms.A.speaking.track; },
    run => { run.log[2].playEnds = []; },
    run => { run.log[3].outcome = "Abgebrochen"; },
    run => { run.recording.partial = true; },
    run => { run.recording.blob.size = 0; },
  ]) {
    const run = attempt();
    update(run);
    assert.deepEqual(available(run, form).map(entry => entry.section), ["Schreiben"]);
  }
  const external = attempt();
  external.captureMethod = "Separates Gerät";
  delete external.recording;
  assert.equal(available(external, form)[1].browser, false);
});

test("binds every guide to the matching material, checks source data and separates paper and digital instructions", () => {
  assert.deepEqual(Object.keys(guides), Object.keys(forms));
  for (const [id, data] of Object.entries(forms)) {
    const guide = guides[id];
    assert.equal(guide.materialId, data.materialId);
    for (const row of data.writing.table.slice(1)) {
      const [percentage, count] = row[2].match(/\d+/g);
      assert.ok(guide.writing[0].evidence.includes(`${count} von ${row[1]}`));
      assert.ok(guide.writing[0].evidence.includes(`${percentage} %`));
    }
    for (const mode of ["digital", "paper"]) {
      const [writing, speaking] = available(attempt(mode), form);
      const write = guideFor(guide, writing);
      const speak = guideFor(guide, speaking);
      assert.equal(write.checks.length, 4);
      assert.equal(speak.checks.length, 4);
      assert.equal(write.checks[2].name, mode === "paper" ? "Begründete Empfehlung" : "Quellen zusammenfassen");
      assert.ok([...write.checks, ...speak.checks].every(check => check.evidence && check.repair));
    }
  }
});

test("exports learner observations with original audio confirmation and without changing first artifacts", () => {
  const run = attempt("paper");
  const original = JSON.stringify(run);
  const [writing, speaking] = available(run, form);
  const writingReview = newReview(writing, guideFor(guides.C, writing));
  const speechReview = newReview(speaking, guideFor(guides.C, speaking));
  speechReview.checks[0].status = "Nacharbeiten";
  speechReview.priority = "Vorschlag und beide Gründe";
  speechReview.note = "00:30 – Zweiter Grund fehlt.";
  assert.deepEqual(describe(run), []);
  run.productiveReviews = new Map([["Schreiben", writingReview], ["Sprechen", speechReview]]);
  const report = describe(run).join("\n");
  assert.match(report, /handschriftliche Fassung liegt nach eigener Angabe vor/);
  assert.match(report, /Ton hörbar · Browser · selbst bestätigt/);
  assert.match(report, /Vorschlag und beide Gründe · Nacharbeiten/);
  assert.match(report, /00:30 – Zweiter Grund fehlt\./);
  delete run.productiveReviews;
  assert.equal(JSON.stringify(run), original);
});
