"use strict";

const assert = require("node:assert/strict");
const test = require("node:test");
const { eligible, compare } = require("../assets/testdaf-mini-run/receptive-review.js");

const form = {
  reading: { items: ["L1", "L2", "L3", "L4", "L5"] },
  listening: { track: "testdaf-mini-c-hoeren.mp3", items: ["H1", "H2", "H3", "H4", "H5"] },
};
const reading = { section: 0, label: "Lesen · Text und Aussagen", outcome: "Abgegeben", answer: ["belegt", "", "", "", ""] };
const playback = { section: 1, label: "Hören · Beitrag", track: form.listening.track,
  outcome: "Wiedergabe beendet", playStarts: [0], playEnds: [1] };
const listening = { section: 1, label: "Hören · Aussagen", outcome: "Zeitlimit", answer: [1, 2, 4] };

test("withholds both keys until an attempt ends and uses the completed digital phases", () => {
  const attempt = { mode: "digital", finished: new Set([0, 1]), log: [reading, playback, listening] };
  assert.deepEqual(eligible(attempt, form), []);
  const ended = { ...attempt, end: "2026-11-25T10:00:00.000Z" };
  assert.deepEqual(eligible({ ...ended, mode: "paper" }, form), []);
  assert.deepEqual(eligible({ ...ended, finished: new Set([0]) }, form).map(item => item.section), ["Lesen"]);
  assert.deepEqual(eligible(ended, form).map(item => item.answers), [reading.answer, listening.answer]);
});

test("paper review requires both working and final transfer phases and both listening plays", () => {
  const transfer = (section, label) => ({ section, label: `${label} · Antwortblatt`, outcome: "Zeitlimit" });
  const paper = { mode: "paper", end: "2026-11-26T10:00:00.000Z", finished: new Set([0, 1]), log: [
    { ...reading, answer: undefined }, transfer(0, "Lesen"),
    { ...playback, playStarts: [0, 2], playEnds: [1, 3] },
    { ...listening, answer: undefined }, transfer(1, "Hören"),
  ] };
  assert.deepEqual(eligible(paper, form).map(item => [item.section, item.paper, item.answers]),
    [["Lesen", true, undefined], ["Hören", true, undefined]]);
  assert.deepEqual(eligible({ ...paper, log: paper.log.slice(0, -1) }, form).map(item => item.section), ["Lesen"]);
  paper.log[2].playEnds.pop();
  assert.deepEqual(eligible(paper, form).map(item => item.section), ["Lesen"]);
});

test("paper solution comparison displays evidence without inferring marks or scores", () => {
  const key = [[true, "first"], [false, "second"]];
  const report = compare("Hören", undefined, key);
  assert.match(report.summary, /erst.*endgültigen Antwortblatt/);
  assert.deepEqual(report.rows, [{ expected: true, evidence: "first" }, { expected: false, evidence: "second" }]);
});

test("leaves listening pending after failed playback, wrong source or interrupted answers", () => {
  const run = { mode: "digital", end: "2026-11-25T10:00:00.000Z", finished: new Set([1]) };
  for (const log of [
    [{ ...playback, playEnds: [] }, listening],
    [{ ...playback, track: "other.mp3" }, listening],
    [{ ...playback, outcome: "Technischer Ausfall" }, listening],
    [playback, { ...listening, outcome: "Abgebrochen" }],
  ]) {
    assert.deepEqual(eligible({ ...run, log }, form), []);
  }
  assert.deepEqual(eligible({ ...run, log: [playback, { ...listening, answer: [] }] }, form)[0].answers, []);
});

test("counts reading omissions without changing the answers", () => {
  const answers = Object.freeze(["belegt", "", "offen", "offen", "belegt"]);
  const key = [["belegt", "1"], ["widersprochen", "2"], ["offen", "3"], ["widersprochen", "4"], ["belegt", "5"]];
  const result = compare("Lesen", answers, key);
  assert.match(result.summary, /^3 von 5/);
  assert.deepEqual(result.rows.map(row => row.correct), [true, false, true, false, true]);
  assert.equal(result.rows[1].actual, "");
});

test("reports listening hits, extra marks and a wrong selection count separately", () => {
  const key = [[true, "1"], [false, "2"], [false, "3"], [true, "4"], [false, "5"]];
  const result = compare("Hören", [1, 2, 4], key);
  assert.match(result.summary, /2 von 2 .*Zusätzliche Markierungen · 1/);
  assert.match(result.summary, /Sie haben 3 gesetzt/);
  assert.deepEqual(result.rows.map(row => row.correct), [true, false, true, true, true]);
});
