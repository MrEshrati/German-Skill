"use strict";

const assert = require("node:assert/strict");
const { test } = require("node:test");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { runInNewContext } = require("node:vm");
const { available, withDeliveryChecks, newReview, describe } = require("../assets/testdaf-speaking-review.js");

function localData(path, key) {
  const window = {};
  runInNewContext(readFileSync(join(__dirname, "..", "assets", path), "utf8"), { window });
  return JSON.parse(JSON.stringify(window[key]));
}
const digital = localData("testdaf-digital-speaking-run/tasks.js", "SPEAKING_TASKS");
const paper = localData("testdaf-paper-productive-run/tasks.js", "PAPER_PRODUCTIVE_TASKS");
const guides = localData("testdaf-speaking-review-guide.js", "SPEAKING_REVIEW_GUIDE");

function completed(task) {
  const media = [{ label: "Antwortaufforderung", path: task.cue, start: 40, end: 50 }];
  if (task.contribution) media.unshift({ label: "Beitrag", path: task.contribution, start: 20, end: 30 });
  return { task, media, start: 10, answerStart: 60, end: 90, outcome: "Abgegeben", method: "Browser", audio: { size: 1024 } };
}

test("offers every completed speaking task only after closing the relevant run", () => {
  const results = digital.map(completed);
  assert.deepEqual(available({ results }, "Sprechen"), []);
  const expected = Array.from({ length: 7 }, (_, i) => `Sprechen-D${i + 1}`);
  assert.deepEqual(available({ end: new Date(), results }, "Sprechen").map(entry => entry.id), expected);
  const paperRun = { end: new Date(), results: paper.map(completed) };
  assert.deepEqual(available(paperRun).map(entry => entry.id), expected.map(id => id.replace("-D", "-P")));
});

test("rejects interrupted responses, partial or missing browser audio and unplayed or wrong input", () => {
  const results = digital.map(completed);
  results[0].outcome = "Abgebrochen";
  results[1].audio.size = 0;
  results[2].partial = true;
  results[3].media[0].end = null;
  results[4].media[0].path = digital[0].cue;
  results[5].media[0].path = digital[3].contribution;
  results[6].answerStart = null;
  assert.deepEqual(available({ end: new Date(), results }, "Sprechen"), []);
});

test("separate-device responses remain eligible for learner confirmation with no assumed capture", () => {
  const record = completed(digital[3]);
  delete record.audio;
  record.method = "Separates Gerät";
  const [entry] = available({ end: new Date(), results: [record] }, "Sprechen");
  assert.equal(entry.browser, false);
  assert.equal(entry.record.audio, undefined);
  const review = newReview(entry, withDeliveryChecks(guides.D4));
  assert.equal(review.contribution, true);
  assert.equal(review.method, "Separates Gerät");
  assert.ok(review.checks.every(check => check.status === "Noch offen"));
});

test("all fourteen task guides provide two content checks and two shared delivery checks", () => {
  assert.deepEqual(Object.keys(guides), [...digital.map(task => `D${task.number}`), ...paper.slice(1).map(task => task.mediaTitle)]);
  for (const guide of Object.values(guides)) {
    const { checks } = withDeliveryChecks(guide);
    assert.equal(checks.length, 4);
    assert.equal(new Set(checks.map(check => check.name)).size, 4);
    assert.ok(checks.every(check => check.evidence && /\d+ Sekunden/.test(check.repair)));
  }
  const sourceTable = digital[3].table;
  assert.deepEqual(paper[3].table, sourceTable);
  assert.deepEqual(paper[6].table, sourceTable);
  for (const code of ["D4", "P3", "P6"]) {
    const evidence = guides[code].checks.map(check => check.evidence).join(" ");
    for (const row of sourceTable.slice(1)) {
      for (const value of row.slice(1)) assert.ok(evidence.includes(value), `${code}: ${value}`);
    }
  }
  assert.match(guides.D4.checks[0].evidence, /behauptet.*25 % auf 35 %.*Grafik zeigt 25 % in beiden Jahren/);
  assert.match(guides.D6.checks[0].evidence, /teilweise Reservierungen.*Löschung.*Auswertung.*unbekannt/);
});

test("exports learner-confirmed sound and source evidence separately from the unchanged attempt", () => {
  const results = [completed(digital[3]), completed(digital[0])];
  const attempt = { end: new Date(), results };
  const original = JSON.stringify(results);
  assert.deepEqual(describe(attempt), []);
  const [entry] = available(attempt, "Sprechen");
  const review = newReview(entry, withDeliveryChecks(guides.D4));
  review.checks[0].status = "Nacharbeiten";
  review.priority = review.checks[0].name;
  review.note = "00:14 – Onlinequote korrigieren.";
  attempt.speakingReviews = new Map([[entry.id, review]]);
  const report = describe(attempt).join("\n");
  assert.match(report, /manuellen Selbstbeurteilung des Lernenden/);
  assert.match(report, /Ton hörbar · Browser · selbst bestätigt/);
  assert.match(report, /Antwortaufforderung und Hörbeitrag.*selbst bestätigt/);
  assert.match(report, /Hörbeitrag mit Grafik vergleichen · Nacharbeiten/);
  assert.match(report, /Priorität für die nächste Übung · Hörbeitrag mit Grafik vergleichen/);
  assert.match(report, /00:14 – Onlinequote korrigieren\./);
  assert.equal(JSON.stringify(results), original);
});
