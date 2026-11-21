const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const source = fs.readFileSync(path.join(__dirname, "../assets/testdaf-mini-run/speaking-capture.js"), "utf8");

function fixture() {
  let stopDeadline;
  const track = new EventTarget();
  track.readyState = "live";
  track.enabled = true;
  track.stop = () => { track.readyState = "ended"; };
  const stream = { getAudioTracks: () => [track], getTracks: () => [track] };
  class Recorder extends EventTarget {
    state = "inactive";
    mimeType = "audio/webm";
    start() { this.state = "recording"; }
    stop() {
      this.state = "inactive";
      queueMicrotask(() => {
        this.push("last");
        this.dispatchEvent(new Event("stop"));
      });
    }
    push(part) {
      const event = new Event("dataavailable");
      event.data = new Blob([part], { type: this.mimeType });
      this.dispatchEvent(event);
    }
  }
  const Capture = vm.runInNewContext(source + "\nSpeakingCapture;", {
    Blob, navigator: { mediaDevices: { getUserMedia: async () => stream } },
    MediaRecorder: Recorder,
    setTimeout: action => { stopDeadline = action; },
    clearTimeout: () => { stopDeadline = null; },
  });
  return { Capture, track, expireStop: () => stopDeadline() };
}

test("keeps the track disabled until the response and preserves the final chunk", async () => {
  const { Capture, track } = fixture();
  const capture = await Capture.connect();
  assert.equal(track.enabled, false);
  capture.start(() => assert.fail("Unplanned interruption"));
  assert.equal(track.enabled, true);
  capture.recorder.push("first-");
  const first = capture.finish();
  assert.equal(first, capture.finish());
  assert.equal(track.readyState, "ended");
  const result = await first;
  assert.equal(await result.blob.text(), "first-last");
  assert.equal(result.interrupted, false);
  assert.ok(result.stopRequested >= result.startedAt);
});

test("device loss preserves the captured portion and marks it interrupted", async () => {
  const { Capture, track } = fixture();
  const capture = await Capture.connect();
  capture.start(() => capture.finish());
  capture.recorder.push("partial-");
  track.stop();
  track.dispatchEvent(new Event("ended"));
  const result = await capture.result;
  assert.equal(await result.blob.text(), "partial-last");
  assert.equal(result.interrupted, true);
});

test("an unused connection releases the device without starting a recording", async () => {
  const { Capture, track } = fixture();
  const capture = await Capture.connect();
  capture.release();
  assert.equal(track.readyState, "ended");
  assert.equal(capture.recorder.state, "inactive");
  assert.throws(() => capture.start(() => {}), /disconnected/);
});

test("a missing stop event preserves available chunks as a partial recording", async () => {
  const { Capture, track, expireStop } = fixture();
  const capture = await Capture.connect();
  capture.start(() => assert.fail("Unplanned interruption"));
  capture.recorder.push("available");
  capture.recorder.stop = () => { capture.recorder.state = "inactive"; };
  const completion = capture.finish();
  assert.equal(track.readyState, "ended");
  expireStop();
  const result = await completion;
  assert.equal(result.interrupted, true);
  assert.equal(await result.blob.text(), "available");
});
