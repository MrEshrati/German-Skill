"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { runInNewContext } = require("node:vm");
const { available, newReview, describe } = require("../assets/testdaf-writing-review.js");

const assets = join(__dirname, "..", "assets");
function localData(path, key) {
  const window = {};
  runInNewContext(readFileSync(join(assets, path), "utf8"), { window });
  return JSON.parse(JSON.stringify(window[key]));
}
const digital = localData("testdaf-digital-writing-run/tasks.js", "WRITING_TASKS");
const paper = localData("testdaf-paper-productive-run/tasks.js", "PAPER_PRODUCTIVE_TASKS");
const guide = localData("testdaf-writing-review-guide.js", "WRITING_REVIEW_GUIDE");
function completed(task) {
  return { task, start: 100, end: 200, outcome: "Abgegeben", answers: { text: "Erster Text." } };
}

test("offers writing guidance only for finalized writing responses after the run closes", () => {
  const results = digital.map(completed);
  assert.deepEqual(available({ results }, "Schreiben"), []);
  assert.deepEqual(available({ end: new Date(), results }, "Schreiben").map(entry => entry.id),
    ["Schreiben-D1", "Schreiben-D2"]);
  results[1].outcome = "Abgebrochen";
  assert.deepEqual(available({ end: new Date(), results }, "Schreiben").map(entry => entry.id), ["Schreiben-D1"]);
  results[0].end = null;
  assert.deepEqual(available({ end: new Date(), results }, "Schreiben"), []);
});

test("handwriting guidance excludes speaking and interrupted writing", () => {
  const results = paper.map(completed);
  const attempt = { end: new Date(), results };
  const entries = available(attempt);
  assert.equal(entries.length, 1);
  assert.equal(entries[0].id, "Schreiben");
  assert.equal(entries[0].paper, true);
  results[0].outcome = "Technischer Ausfall";
  assert.deepEqual(available(attempt), []);
});

test("all three guides cover distinct task evidence and match both source tables", () => {
  assert.deepEqual(Object.keys(guide), ["Schreiben-D1", "Schreiben-D2", "Schreiben"]);
  for (const item of Object.values(guide)) {
    assert.ok(item.checks.length >= 4);
    assert.equal(new Set(item.checks.map(check => check.name)).size, item.checks.length);
    assert.ok(item.checks.every(check => check.evidence && check.repair.match(/\d Minuten/)));
  }
  const digitalEvidence = guide["Schreiben-D2"].checks[0].evidence;
  for (const [year, all, complete] of digital[1].table.slice(1)) {
    assert.ok(digitalEvidence.includes(`${year}`));
    assert.ok(digitalEvidence.includes(`${complete} von ${all}`));
    assert.ok(digitalEvidence.includes(`${complete / all * 100} %`));
  }
  const paperEvidence = guide.Schreiben.checks[0].evidence;
  for (const row of paper[0].table.slice(1)) {
    for (const percentage of row.slice(1)) assert.ok(paperEvidence.includes(percentage.replace(" %", "")));
  }
});

test("learner judgments and priority stay separate from all original writing evidence", () => {
  const attempt = { end: new Date(), results: digital.map(completed) };
  const original = JSON.stringify(attempt.results);
  assert.deepEqual(describe(attempt), []);
  const review = newReview(guide["Schreiben-D2"], false);
  assert.ok(review.checks.every(check => check.status === "Noch offen"));
  review.checks[0].status = "Nacharbeiten";
  review.priority = review.checks[0].name;
  review.note = "Absatz 1: Quote fehlt.";
  const handwritten = newReview(guide.Schreiben, true);
  attempt.writingReviews = new Map([["Schreiben-D2", review], ["Schreiben", handwritten]]);
  const report = describe(attempt).join("\n");
  assert.match(report, /manuellen Selbstbeurteilung des Lernenden/);
  assert.match(report, /Zahlen und Bezugsgruppe · Nacharbeiten/);
  assert.match(report, /Priorität für die Überarbeitung · Zahlen und Bezugsgruppe/);
  assert.match(report, /Eigener Textbeleg oder nächster Schritt · Absatz 1: Quote fehlt\./);
  assert.match(report, /handschriftliche Fassung liegt nach eigener Angabe vor/);
  assert.equal(JSON.stringify(attempt.results), original);
});
