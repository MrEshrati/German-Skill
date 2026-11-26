"use strict";

let microphone;

function speakingCode(task) {
  return task.mediaTitle || "D" + task.number;
}

function prepareSpeaking(task) {
  const record = current;
  const status = content.querySelector("[role=status]");
  if (SpeakingCapture.available) {
    const connect = button("Mit Browseraufnahme starten", async () => {
      connect.disabled = true;
      status.textContent = "Warten auf die Mikrofonfreigabe.";
      try {
        const selected = await SpeakingCapture.connect();
        if (current !== record || record.start) {
          selected.release();
          return;
        }
        microphone = selected;
        startSpeaking(task, "Browser");
      } catch {
        if (current !== record || record.start) return;
        record.captureNote = "Mikrofonverbindung fehlgeschlagen.";
        status.textContent = "Das Mikrofon konnte nicht verbunden werden. Prüfen Sie die Berechtigung oder wählen Sie ein separates Gerät.";
        connect.disabled = false;
      }
    });
  } else {
    record.captureNote = "Browseraufnahme in dieser Umgebung nicht verfügbar.";
    status.textContent = "Die Browseraufnahme ist hier nicht verfügbar. Verwenden Sie ein separates Gerät.";
  }
  button("Mit separatem Gerät starten", () => startSpeaking(task, "Separates Gerät"), true);
  const last = run.results.at(-1);
  if (last?.audio) {
    button(`${speakingCode(last.task)}-Aufnahme herunterladen`, () => downloadRecording(last), true);
  }
}

function startSpeaking(task, method) {
  Object.assign(current, { start: Date.now(), method, media: [], phases: [] });
  if (task.preview) {
    timedSpeaking("Grafikvorschau", task.preview, "Sehen Sie sich die Daten an und machen Sie Stichpunkte.", true, () => playContribution(task));
  } else if (task.contribution) {
    playContribution(task);
  } else {
    prepareResponse(task);
  }
}

function speakingMaterial() {
  renderSource(add("section", content, "", "speaking-material"), current.task);
}

function timedSpeaking(label, seconds, instruction, showMaterial, next) {
  current.stage = "timed";
  const phase = { label, seconds, start: Date.now() };
  current.phases.push(phase);
  screen(`${speakingCode(current.task)} · ${label}`, instruction);
  if (showMaterial) speakingMaterial();
  countdown(seconds, () => {
    phase.end = Date.now();
    next();
  });
  interruptionButton();
}

function playContribution(task) {
  playPracticeMedia(task.contribution, "Beitrag", task.preview ? speakingMaterial : null, () => prepareResponse(task));
}

function prepareResponse(task) {
  const reading = task.withdrawSource;
  timedSpeaking(reading ? "Lesen und vorbereiten" : "Vorbereitung", task.prepare,
    reading
      ? "Lesen Sie den Bericht und machen Sie Notizen. Der Lesetext schließt sich am Zeitlimit."
      : "Bereiten Sie Ihre Antwort vor. Halten Sie Ihre Stichpunkte bereit.",
    true, () => playPracticeMedia(task.cue, "Antwortaufforderung", null, responseReady));
}

function responseReady() {
  const status = screen(`${speakingCode(current.task)} · Antwort bereit`, microphone
    ? "Starten Sie die Aufnahme und die Antwortzeit gemeinsam."
    : "Starten Sie Ihr separates Gerät unmittelbar vor der Antwortzeit.");
  current.stage = "response-ready";
  if (microphone) {
    const start = button("Aufnahme und Antwortzeit starten", () => {
      try {
        microphone.start(() => endSpeaking("Technischer Ausfall"));
      } catch {
        microphone.release();
        microphone = null;
        current.captureNote = "Die Browseraufnahme konnte nicht starten.";
        status.textContent = "Starten Sie Ihr separates Aufnahmegerät und wählen Sie es unten.";
        start.disabled = true;
        return;
      }
      responseTime();
    });
    button("Separates Gerät ist bereit", () => {
      microphone?.release();
      microphone = null;
      current.method = "Separates Gerät";
      responseTime();
    }, true);
  } else {
    button("Antwortzeit starten", responseTime);
  }
  interruptionButton();
}

function responseTime() {
  const task = current.task;
  const status = screen(`${speakingCode(task)} · Antwortzeit`, microphone
    ? "Aufnahme läuft. Sprechen Sie jetzt."
    : "Sprechen Sie jetzt und speichern Sie anschließend Ihre erste Aufnahme.");
  if (microphone) status.classList.add("capture-status");
  current.stage = "response";
  current.answerStart = Date.now();
  if (!task.withdrawSource) speakingMaterial();
  countdown(task.duration, () => endSpeaking("Zeitlimit"));
  button("Antwort abschließen", () => endSpeaking(Date.now() >= current.deadline ? "Zeitlimit" : "Abgegeben"));
  interruptionButton();
}

async function endSpeaking(outcome, proceed = true) {
  const record = current;
  if (!record?.start || record.stage === "closing") return;
  record.stage = "closing";
  record.end = Date.now();
  stopPlayback();
  if (microphone) {
    const capture = microphone;
    microphone = null;
    if (capture.startedAt) {
      utility.hidden = true;
      screen("Aufnahme wird gespeichert", "Die erste Aufnahme wird für den Download vorbereitet.");
      const result = await capture.finish();
      record.audioTiming = result;
      if (result.interrupted || !result.blob.size) outcome = "Technischer Ausfall";
      if (result.blob.size) {
        record.audio = result.blob;
        record.partial = !["Zeitlimit", "Abgegeben"].includes(outcome);
      }
    } else {
      capture.release();
    }
  }
  utility.hidden = !proceed;
  closeTask(outcome, proceed);
}

function recordingName(record) {
  return `${reportFilePrefix("sprechen")}-${speakingCode(record.task)}.${SpeakingCapture.extension(record.audio)}`;
}

function downloadRecording(record) {
  saveFile(record.audio, recordingName(record));
  record.downloaded = true;
}

function showSpeakingResults(results) {
  const tracks = results.filter(record => record.audio);
  if (!tracks.length) return;
  add("h2", content, "Sprechaufnahmen");
  const list = add("ul", content, "", "recordings");
  for (const record of tracks) {
    const item = add("li", list);
    const label = `${speakingCode(record.task)} · ${record.partial ? "Teilaufnahme" : "Erste Aufnahme"}`;
    add("h3", item, label);
    const audio = add("audio", item);
    audio.controls = true;
    audio.preload = "metadata";
    audio.setAttribute("aria-label", label);
    record.previewUrl = URL.createObjectURL(record.audio);
    audio.src = record.previewUrl;
    const link = add("button", item, `${speakingCode(record.task)}-Aufnahme herunterladen`, "quiet");
    link.type = "button";
    link.addEventListener("click", () => downloadRecording(record));
  }
}

function describeSpeaking(record) {
  const lines = [
    `- Methode ${record.method}`,
    `- Antwortzeitfenster ${record.task.duration} s · begonnen ${timestamp(record.answerStart)}`,
  ];
  if (record.captureNote) lines.push("- " + record.captureNote);
  if (record.graphUnavailable) lines.push("- Grafik nicht geladen. Die Datentabelle war verfügbar.");
  for (const phase of record.phases) lines.push(
    `- ${phase.label} · ${phase.seconds} s geplant · Start ${timestamp(phase.start)} · Ende ${timestamp(phase.end)}`);
  for (const media of record.media) lines.push(
    `- ${media.label} · ${media.path} · angefordert ${timestamp(media.requested)} · Start ${timestamp(media.start)} · Ende ${timestamp(media.end)}`);
  if (record.audioTiming) lines.push(
    `- Aufnahmebeginn ${timestamp(record.audioTiming.startedAt)} · Stopp angefordert ${timestamp(record.audioTiming.stopRequested)}`);
  if (record.audio) lines.push(`- ${record.partial ? "Teilaufnahme" : "Originalaufnahme"} ${recordingName(record)}`);
  else if (record.method === "Separates Gerät" && record.answerStart) lines.push("- Vorhandene Originaldatei oder Zeitmarke separat angeben.");
  else lines.push("- Keine Audiodatei im Protokoll verfügbar.");
  return lines;
}

const speakingControls = {
  reportFiles: results => results.filter(record => record.audio).map(recordingName),
  prepare: prepareSpeaking,
  endTask: endSpeaking,
  stopMedia: stopPlayback,
  describe: describeSpeaking,
  showResults: showSpeakingResults,
  hasUnsavedFiles: results => results.some(record => record.audio && !record.downloaded),
  reset(results) {
    for (const audio of document.querySelectorAll("#content audio, #review audio")) audio.pause();
    for (const record of results) if (record.previewUrl) URL.revokeObjectURL(record.previewUrl);
  },
};

window.addEventListener("pagehide", () => microphone?.release());
