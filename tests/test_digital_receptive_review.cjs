"use strict";

const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");
const { eligible, reviewTask } = require("../assets/testdaf-digital-review.js");

const window = {};
for (const filename of ["testdaf-digital-reading-run/tasks.js", "testdaf-digital-listening-run/tasks.js",
  "testdaf-digital-review-keys.js"]) {
  vm.runInNewContext(readFileSync(path.join(__dirname, "../assets", filename), "utf8"), { window });
}
const keys = window.DIGITAL_RECEPTIVE_KEYS;

test("reading D2 counts each directed adjacency once and preserves blank positions", () => {
  const result = reviewTask(window.READING_TASKS[1], { 1: "C", 2: "E", 4: "C", 5: "E" }, keys.Lesen[2]);
  assert.match(result.summary, /^1 von 4/);
  assert.equal(result.rows[0].actual, "C → E → — → C → E");
  assert.equal(result.rows[2].actual, 1);
  assert.equal(result.rows[3].actual, "C, E");
});

test("reading D6 distinguishes counted placements, extras, unused IDs and gaps", () => {
  const answers = { 1: "Sofortversand", 2: "Bündelversand", 3: "unbenutzt", 4: "Bündelversand" };
  const result = reviewTask(window.READING_TASKS[5], answers, keys.Lesen[6]);
  assert.match(result.summary, /^2 von 4 .*Zusätzliche Zuordnungen · 1.*Als unbenutzt markiert · 1.*Offen · 4/);
  assert.equal(result.rows[1].expected, "unbenutzt");
  assert.equal(result.rows[4].actual, "—");
});

test("selection reviews report hits and extra marks without crediting absent selections", () => {
  const result = reviewTask(window.LISTENING_TASKS[6], { 8: true, 11: true, 13: false }, keys.Hören[7]);
  assert.match(result.summary, /^1 von 4 .*Zusätzliche Markierungen · 1/);
  assert.equal(result.rows.find(row => row.label.startsWith("11 ·")).expected, "frei lassen");
  assert.equal(result.rows.find(row => row.label.startsWith("13 ·")).actual, "frei gelassen");
});

test("free-text listening review presents reference meanings without grading paraphrases", () => {
  const result = reviewTask(window.LISTENING_TASKS[0], { 1: "Zimmer zwölf" }, keys.Hören[1]);
  assert.match(result.summary, /Sinngleiche Antworten/);
  assert.match(result.note, /höchstens zwei Wörter/);
  assert.equal(result.rows[0].actual, "Zimmer zwölf");
  assert.match(result.rows[0].expected, /Raum 12/);
});

test("listening requires completion of the assigned stimulus and any voice orientation", () => {
  const task = window.LISTENING_TASKS[3];
  const record = { task, outcome: "Abgegeben", track: task.audio, answerStart: 30, media: [
    { path: task.audioOrientation, label: "Stimmen kennenlernen", start: 1, end: 10 },
    { path: task.audio, label: "Hörtext", start: 11, end: 28 },
  ] };
  assert.equal(eligible(record, "Hören"), true);
  assert.equal(eligible({ ...record, outcome: "Technischer Ausfall" }, "Hören"), false);
  assert.equal(eligible({ ...record, track: task.track }, "Hören"), false);
  assert.equal(eligible({ ...record, media: record.media.slice(1) }, "Hören"), false);
  assert.equal(eligible({ ...record, media: [record.media[0], { ...record.media[1], end: null }] }, "Hören"), false);
  assert.equal(eligible({ ...record, answerStart: undefined }, "Hören"), false);
});
