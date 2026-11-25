"use strict";

const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");
const { available, compare } = require("../assets/testdaf-paper-receptive-run/review.js");

const window = {};
for (const filename of ["tasks.js", "review-keys.js"]) {
  vm.runInNewContext(readFileSync(path.join(__dirname, "../assets/testdaf-paper-receptive-run", filename), "utf8"), { window });
}
const keys = window.PAPER_RECEPTIVE_KEYS;

function attempt() {
  return {
    mode: "typed", end: new Date(), results: window.PAPER_TASKS.map(task => ({
      task, outcome: "Abgegeben", answers: {},
      media: task.response?.map((_, index) => ({ label: "Wiedergabe " + (index + 1), path: task.track, start: 1, end: 2 })),
      windows: task.response?.map((_, index) => ({ number: index + 1, start: 2, end: 3 })),
    })),
  };
}

test("offers all six task keys only after the correct work and transfer phases finish", () => {
  const run = attempt();
  assert.equal(available({ ...run, end: undefined }).length, 0);
  assert.equal(available(run).length, 6);
  run.results[1].outcome = "Abgebrochen";
  run.results[2].outcome = "Technischer Ausfall";
  assert.deepEqual(available(run).map(review => review.id), ["Hören-P2", "Hören-P3"]);
  run.results[5].outcome = "Abgebrochen";
  assert.equal(available(run).length, 0);
});

test("requires both P3 plays and their response phases", () => {
  const run = attempt();
  const p3 = run.results[4];
  p3.media[1].end = undefined;
  assert.equal(available(run).some(review => review.id === "Hören-P3"), false);
  p3.media[1].end = 2;
  p3.windows[1].end = undefined;
  assert.equal(available(run).some(review => review.id === "Hören-P3"), false);
  p3.windows[1].end = 3;
  assert.equal(available(run).some(review => review.id === "Hören-P3"), true);
});

test("uses final typed choices and distinguishes blanks from changes", () => {
  const run = attempt();
  run.results[0].answers = { 1: "B", 2: "I" };
  run.results[1].answers = { 1: "I", 3: "H" };
  const review = available(run)[0];
  const result = compare(review, keys[review.id], true);
  assert.match(result.summary, /^1 von 10 .*Offen · 8/);
  assert.match(result.note, /Übertragung · 3/);
  assert.equal(result.rows[0].work, "B");
  assert.equal(result.rows[0].final, "I");
});

test("retains both P3 work versions and leaves short answers for human comparison", () => {
  const run = attempt();
  run.results[4].firstPass = { 1: "vor dem zweiten Hören" };
  run.results[4].answers = { 1: "nach dem zweiten Hören" };
  run.results[5].answers = { "P3-1": "meine Übertragung" };
  const review = available(run).at(-1);
  const result = compare(review, keys[review.id], true);
  assert.match(result.summary, /Sinngleiche Antworten/);
  assert.deepEqual([result.rows[0].firstPass, result.rows[0].work, result.rows[0].final],
    ["vor dem zweiten Hören", "nach dem zweiten Hören", "meine Übertragung"]);
  assert.match(result.rows[4].answer, /freiwillige Teilnahme und kleine Zahl/);
  assert.equal(result.rows[0].correct, undefined);
});

test("paper mode compares the key directly without inferring blanks or scores", () => {
  const review = available({ ...attempt(), mode: "paper" })[0];
  const result = compare(review, keys[review.id], false);
  assert.match(result.summary, /Papierbogen/);
  assert.equal(result.rows[0].answer, "B");
  assert.equal(result.rows[0].final, undefined);
  assert.equal(result.rows[0].correct, undefined);
});
