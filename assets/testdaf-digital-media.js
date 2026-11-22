"use strict";

let player;

function playPracticeMedia(path, label, render, next) {
  const task = current.task;
  const status = screen(`${task.mediaTitle || "D" + task.number} · ${label}`, "Wiedergabe wird vorbereitet.");
  current.stage = "loading";
  const wrap = add("div", content, "", "media");
  const video = path.endsWith(".mp4");
  const clip = add(video ? "video" : "audio", wrap);
  if (video) {
    wrap.classList.add("under-video");
    clip.playsInline = true;
    clip.disablePictureInPicture = true;
    clip.setAttribute("aria-label", `Video zu D${task.number}`);
  } else {
    wrap.hidden = true;
  }
  clip.src = "../" + path;
  clip.preload = "auto";
  if (render) render();
  const inputs = content.querySelectorAll("input, select");
  for (const input of inputs) input.disabled = true;
  const record = { label, path, requested: Date.now() };
  current.media.push(record);
  player = clip;
  const failed = () => {
    if (player !== clip || current.stage === "failed") return;
    current.stage = "failed";
    for (const input of inputs) input.disabled = true;
    status.textContent = "Die Datei konnte nicht vollständig abgespielt werden. Halten Sie die Störung fest.";
  };
  const start = () => {
    clip.play().catch(error => {
      if (player !== clip) return;
      if (error.name === "NotAllowedError" && !record.start) {
        status.textContent = "Starten Sie die Wiedergabe über die Schaltfläche.";
        const retry = button("Wiedergabe starten", () => {
          retry.remove();
          start();
        });
        retry.focus();
      } else {
        failed();
      }
    });
  };
  clip.addEventListener("error", failed, { once: true });
  clip.addEventListener("playing", () => {
    if (player !== clip) return;
    record.start = Date.now();
    current.stage = "playing";
    for (const input of inputs) input.disabled = false;
    status.textContent = video ? "Video läuft. Die Aufgabe bleibt sichtbar." : "Wiedergabe läuft.";
  }, { once: true });
  clip.addEventListener("ended", () => {
    if (player !== clip || !record.start || current.stage === "failed") return;
    record.end = Date.now();
    player = null;
    next();
  }, { once: true });
  interruptionButton();
  start();
}

function stopPlayback() {
  if (!player) return;
  const clip = player;
  player = null;
  clip.pause();
}
