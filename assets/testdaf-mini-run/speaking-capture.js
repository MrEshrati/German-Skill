"use strict";

class SpeakingCapture {
  static get available() {
    return typeof MediaRecorder === "function" && typeof navigator.mediaDevices?.getUserMedia === "function";
  }

  static async connect() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    try {
      return new SpeakingCapture(stream);
    } catch (error) {
      for (const track of stream.getTracks()) track.stop();
      throw error;
    }
  }

  static extension(blob) {
    const extensionByType = {
      "audio/webm": "webm",
      "video/webm": "webm",
      "audio/ogg": "ogg",
      "audio/mp4": "m4a",
      "audio/mpeg": "mp3",
      "audio/wav": "wav",
    };
    const type = blob.type.split(";")[0];
    return extensionByType[type] || "audio";
  }

  constructor(stream) {
    this.tracks = stream.getAudioTracks();
    if (!this.tracks.some(track => track.readyState === "live")) {
      throw new Error("No live audio track");
    }
    this.recorder = new MediaRecorder(stream);
    this.chunks = [];
    this.result = new Promise(resolve => { this.resolve = resolve; });
    this.recorder.addEventListener("dataavailable", event => {
      if (event.data.size && !this.settled) this.chunks.push(event.data);
    });
    this.recorder.addEventListener("error", () => this.interrupt());
    this.recorder.addEventListener("stop", () => {
      if (!this.stopRequested) this.interrupt();
      this.settle();
    }, { once: true });
    for (const track of this.tracks) {
      track.enabled = false;
      track.addEventListener("ended", () => {
        if (this.startedAt && !this.stopRequested) this.interrupt();
      });
    }
  }

  start(onInterrupt) {
    if (!this.tracks.some(track => track.readyState === "live")) throw new Error("Microphone disconnected");
    for (const track of this.tracks) track.enabled = true;
    this.recorder.start(1000);
    this.startedAt = Date.now();
    this.onInterrupt = onInterrupt;
  }

  interrupt() {
    this.interrupted = true;
    if (!this.stopRequested) this.onInterrupt?.();
  }

  finish() {
    if (this.stopRequested || this.settled) return this.result;
    this.stopRequested = Date.now();
    // A browser that fails to emit stop must still release the device and allow export.
    this.stopTimeout = setTimeout(() => {
      this.interrupted = true;
      this.settle();
    }, 4000);
    try {
      if (this.recorder.state !== "inactive") this.recorder.stop();
    } catch {
      this.interrupted = true;
      this.settle();
    }
    this.release();
    return this.result;
  }

  settle() {
    if (this.settled) return;
    this.settled = true;
    this.stopRequested ??= Date.now();
    clearTimeout(this.stopTimeout);
    this.release();
    const type = this.chunks[0]?.type || this.recorder.mimeType;
    const blob = new Blob(this.chunks, { type });
    this.chunks = [];
    this.resolve({
      blob,
      startedAt: this.startedAt,
      stopRequested: this.stopRequested,
      interrupted: Boolean(this.interrupted),
    });
  }

  release() {
    for (const track of this.tracks) if (track.readyState !== "ended") track.stop();
  }
}
