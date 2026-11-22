"use strict";

const assert = require("node:assert/strict");
const test = require("node:test");
const { parse, group, preferred, matchFiles, bundle } = require("../assets/testdaf-rehearsal-review/reports.js");

const id = "0123456789abcdef";
const other = "abcdef0123456789";
const start = "2026-11-22T10:11:12.000Z";
const end = "2026-11-22T10:11:22.000Z";
const recording = `digitaltraining-1-sprechen-${id}-2026-11-22T10-11-12.000Z-D2.webm`;

function report(title, options = {}) {
  const { name = "protokoll.md", attempt = id, final = true, header = "", notes = "" } = options;
  return parse(name, [
    "# " + title, "", "- Versuchs-ID " + attempt, "- Beginn " + start,
    "- Ende " + (final ? end : "Offener Zwischenstand"), header,
    "", "## Arbeitsbedingungen und Vorwissen", "", notes, "",
  ].join("\r\n"));
}

test("groups reported sections by both format and attempt", () => {
  const lesen = report("Digitaltraining 1 · Leseprotokoll");
  const horen = report("Digitaltraining 1 · Hörprotokoll", { attempt: other });
  const papier = report("Papiertraining 1 · Lese- und Hörprotokoll");
  const old = parse("alt.md", "# Digitaltraining 1 · Schreibprotokoll\n\n- Beginn " + start +
    "\n- Ende " + end + "\n\n## Arbeitsbedingungen und Vorwissen\n\n- Versuchs-ID " + id + "\n");
  assert.match(old.issue, /Keine gemeinsame Versuchs-ID/);
  const attempts = group([lesen, horen, papier, old]);
  assert.equal(attempts.size, 3);
  const digital = attempts.get("Digitaltraining 1 · " + id);
  assert.deepEqual([...digital.sections], [["Lesen", [lesen]], ["Hören", []], ["Schreiben", []], ["Sprechen", []]]);
  assert.deepEqual([...attempts.get("Papiertraining 1 · " + id).sections.keys()],
    ["Lesen und Hören", "Schreiben und Sprechen"]);
});

test("preselects a unique final report and leaves ambiguous duplicates for the learner", () => {
  const progress = report("Digitaltraining 1 · Leseprotokoll", { final: false });
  const closed = report("Digitaltraining 1 · Leseprotokoll");
  assert.equal(preferred([progress]), progress);
  assert.equal(preferred([progress, closed]), closed);
  assert.equal(preferred([progress, progress]), undefined);
  assert.equal(preferred([closed, closed]), undefined);
});

test("matches browser audio against header metadata, task, attempt and section start", () => {
  const wrongAttempt = recording.replace(id, other);
  const wrongStart = recording.replace("10-11-12", "10-11-13");
  const wrongTask = recording.replace("D2.webm", "P2.webm");
  const fromNotes = recording.replace("D2.webm", "D4.webm");
  const variant = recording.replace("D2.webm", "D3.audio");
  const speaking = report("Digitaltraining 1 · Sprechprotokoll", {
    header: [recording, wrongAttempt, wrongStart, wrongTask, variant].map(name => "- Aufnahmedatei " + name).join("\r\n"),
    notes: "- Aufnahmedatei " + fromNotes,
  });
  assert.deepEqual(speaking.recordings, [recording, variant]);
  assert.deepEqual(matchFiles([speaking], [fromNotes, "seite-1.jpg", recording, wrongAttempt]), {
    matched: [recording], missing: [variant], manual: ["seite-1.jpg"], unrelated: [fromNotes, wrongAttempt],
  });
});

test("exports partial coverage and preserves raw report text and filenames inside a safe literal block", () => {
  const schreiben = report("Digitaltraining 1 · Schreibprotokoll", {
    final: false, notes: "Erste Antwort\n~~~~\n## Text innerhalb des Originalprotokolls",
  });
  const attempt = group([schreiben]).values().next().value;
  const result = bundle(attempt, new Map([["Schreiben", schreiben]]), {
    matched: [], missing: [], manual: ["seite.md\n~~~"], unrelated: ["andere.webm"],
  });
  assert.match(result, /Lesen · Protokoll fehlt/);
  assert.match(result, /Schreiben · Zwischenstand/);
  assert.ok(result.includes(`~~~~~\n${schreiben.text}~~~~~`));
  assert.ok(result.includes("~~~~\nseite.md\n~~~\n~~~~"));
  assert.doesNotMatch(result, /andere\.webm/);
});
