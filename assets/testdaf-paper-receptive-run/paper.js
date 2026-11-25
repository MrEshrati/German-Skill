"use strict";

function typed() {
  return run.mode === "typed";
}

function startPaperPhase() {
  current.start = Date.now();
  current.stage = "answer";
}

function preparePaper(task) {
  if (task.kind === "read") {
    button("Auf Papier beginnen", () => beginReading(task, "paper"));
    button("Am Bildschirm beginnen", () => beginReading(task, "typed"), true);
  } else if (task.kind === "transfer") {
    button("Übertragungszeit starten", () => beginTransfer(task));
  } else {
    button("Aufgabe starten", () => beginListening(task));
  }
}

function beginReading(task, mode) {
  run.mode = mode;
  startPaperPhase();
  screen("Lesen · Arbeitsphase", typed()
    ? "Bearbeiten Sie die drei Aufgaben. Ihre Arbeitsantworten bleiben für die Übertragung erhalten."
    : "Bearbeiten Sie die drei Aufgaben und notieren Sie Ihre Arbeitsantworten auf Papier.");
  const links = add("nav", content, "", "paper-nav");
  links.setAttribute("aria-label", "Leseaufgaben");
  task.groups.forEach((group, index) => {
    add("a", links, "Aufgabe " + (index + 1)).href = "#reading-" + (index + 1);
    const section = add("section", content, "", "paper-group");
    section.id = "reading-" + (index + 1);
    add("h2", section, group.title);
    const layout = add("div", section, "", "paper-grid");
    renderSource(add("div", layout, "", "paper-source"), group);
    renderItems(layout, group, typed());
  });
  countdown(task.duration, () => closeTask("Zeitlimit"));
  answerButtons();
}

function renderItems(container, group, editable) {
  const list = add("ol", container, "", "paper-items");
  list.start = Number(group.items[0].id);
  for (const item of group.items) {
    const row = add("li", list);
    if (item.options) {
      renderQuestion(row, item.id, [item.text, ...item.options], editable);
    } else if (editable) {
      const tag = add("label", row);
      const caption = add("span", tag, item.text);
      answerField(tag, caption, item.id, group.choices);
    } else {
      row.textContent = item.text;
    }
  }
}

function answerField(parent, caption, id, choices) {
  const label = caption.id = "answer-" + id;
  const value = current.answers[id] || "";
  let field;
  if (choices.length) {
    field = add("select", parent);
    add("option", field, "–").value = "";
    for (const choice of choices) add("option", field, choice).value = choice;
    field.addEventListener("change", () => update(id, field.value));
  } else {
    field = add("input", parent);
    field.type = "text";
    field.spellcheck = false;
    field.addEventListener("input", () => update(id, field.value));
  }
  field.setAttribute("aria-labelledby", label);
  field.value = value;
}

function beginListening(task) {
  startPaperPhase();
  current.stage = "preview";
  current.media = [];
  current.windows = [];
  current.previewStart = Date.now();
  screen(`${task.step} · Vorschau`, "Lesen Sie die Fragen oder Aussagen.");
  listeningItems(task, false);
  countdown(task.preview, () => {
    current.previewEnd = Date.now();
    playListening(task, 0);
  });
  interruptionButton();
}

function listeningItems(task, editable) {
  if (task.choices.length) add("p", content, "Entscheiden Sie für jede Aussage zwischen R (richtig) und F (falsch).");
  else add("p", content, "Antworten Sie mit Stichworten.");
  const worksheet = add("div", content, "", "worksheet");
  renderItems(worksheet, task, editable);
}

function playListening(task, index) {
  playPracticeMedia(task.track, `Wiedergabe ${index + 1}`, () => listeningItems(task, typed()), () => afterListening(task, index));
}

function afterListening(task, index) {
  const final = index === task.response.length - 1;
  const status = !final && !typed()
    ? "Halten Sie Ihre erste Arbeitsfassung bis zum Ablauf der Minute auf einem separaten Blatt fest."
    : "Ergänzen Sie Ihre Arbeitsantworten.";
  current.stage = "answer";
  const window = { number: index + 1, start: Date.now(), seconds: task.response[index] };
  current.windows.push(window);
  screen(`${task.step} · Arbeitsantworten ${index + 1}`, status);
  listeningItems(task, typed());
  countdown(window.seconds, () => {
    window.end = Date.now();
    if (final) {
      closeTask("Zeitlimit");
    } else {
      current.firstPass = { ...current.answers };
      playListening(task, index + 1);
    }
  });
  if (final) answerButtons();
  else interruptionButton();
}

function transferGroups(task) {
  const [reading, , ...remaining] = window.PAPER_TASKS;
  if (task.number === 2) {
    const work = run.results.find(record => record.task === reading)?.answers || {};
    return reading.groups.map(group => ({ ...group, work, prefix: "" }));
  }
  return remaining.filter(item => item.kind === "listen").map(item => ({
    title: item.step, items: item.items, choices: item.choices, prefix: item.step + "-",
    work: run.results.find(record => record.task === item)?.answers || {},
  }));
}

function beginTransfer(task) {
  startPaperPhase();
  screen(task.label, typed()
    ? "Übertragen Sie die eingefrorenen Arbeitsantworten links einzeln in die leeren endgültigen Felder."
    : "Legen Sie die Aufgaben weg. Übertragen Sie Ihre Arbeitsantworten auf den separaten Bogen und bewahren Sie beide Fassungen auf.");
  if (typed()) {
    for (const group of transferGroups(task)) transferFields(group);
  }
  countdown(task.duration, () => closeTask("Zeitlimit"));
  answerButtons();
}

function transferFields(group) {
  add("h2", content, group.title);
  const table = add("table", add("div", content, "", "table"), "", "transfer-table");
  const headings = add("tr", add("thead", table));
  for (const label of ["Nr.", "Arbeitsantwort", "Endgültige Antwort"]) add("th", headings, label).scope = "col";
  const body = add("tbody", table);
  for (const item of group.items) {
    const row = add("tr", body);
    const id = group.prefix + item.id;
    const marker = add("th", row, id);
    marker.scope = "row";
    add("td", row, group.work[item.id] || "—");
    answerField(add("td", row), marker, id, group.choices);
  }
}

function paperValues(items, answers, prefix = "") {
  return items.map(({ id }) => `${prefix + id}: ${answers[prefix + id] || "—"}`).join(" · ");
}

function describeReading(record) {
  if (!typed()) return ["- Arbeitsantworten auf Papier separat beifügen."];
  return record.task.groups.map(group => paperValues(group.items, record.answers));
}

function describeListening(record) {
  const lines = [`- Vorschau ${timestamp(record.previewStart)} bis ${timestamp(record.previewEnd)}`];
  for (const play of record.media) lines.push(
    `- ${play.label} · ${play.path} · angefordert ${timestamp(play.requested)} · Start ${timestamp(play.start)} · Ende ${timestamp(play.end)}`);
  for (const window of record.windows) lines.push(
    `- Antwortfenster ${window.number} · ${window.seconds} s geplant · Beginn ${timestamp(window.start)} · Ende ${timestamp(window.end)}`);
  if (record.firstPass) {
    lines.push(typed()
      ? "- Erste Arbeitsfassung P3 · " + paperValues(record.task.items, record.firstPass)
      : "- Erste Arbeitsfassung P3 auf Papier separat beifügen, falls gesichert.");
  }
  if (typed() && record.media.some(play => play.start)) {
    lines.push("- Letzte verfügbare Arbeitsfassung · " + paperValues(record.task.items, record.answers));
  }
  if (!typed()) lines.push("- Vorhandene Arbeitsantworten und Stichpunkte separat beifügen.");
  return lines;
}

function describeTransfer(record) {
  if (!typed()) return ["- Separaten Papierbogen beifügen, falls vorhanden. Den Arbeitsstand separat aufbewahren."];
  const lines = [];
  const differences = [];
  for (const group of transferGroups(record.task)) {
    lines.push(paperValues(group.items, record.answers, group.prefix));
    for (const { id } of group.items) {
      const work = group.work[id] || "";
      const final = record.answers[group.prefix + id] || "";
      if (work !== final) differences.push(group.prefix + id);
    }
  }
  lines.push("- Abweichende Einträge gegenüber dem Arbeitsstand · " + (differences.join(", ") || "keine"));
  return lines;
}

function describePaper(record) {
  const heading = record.task.kind === "transfer" ? "Übertragungsphase" : "Arbeitsphase";
  const lines = [`- ${heading} · ${submitted(record) ? "abgeschlossen" : "unterbrochen"}`];
  if (record.task.duration) lines.push(`- Zeitfenster ${record.task.duration} s`);
  if (record.task.kind === "read") return [...lines, ...describeReading(record)];
  if (record.task.kind === "listen") return [...lines, ...describeListening(record)];
  return [...lines, ...describeTransfer(record)];
}

function finishPaper(outcome, proceed) {
  const window = current.stage === "answer" ? current.windows?.at(-1) : null;
  if (window) window.end ??= Date.now();
  closeTask(outcome, proceed);
}

if (window.PAPER_TASKS) {
  initDigitalSession({
    tasks: window.PAPER_TASKS,
    formName: "Papiertraining 1",
    formSlug: "papiertraining-1",
    name: "Papiertraining",
    report: "Lese- und Hörprotokoll",
    slug: "lesen-hoeren",
    intro: "Verwenden Sie die 30 Lese- und 25 Höraufgaben aus Papiertraining 1. Lesen und Hören haben jeweils eine eigene Übertragungsphase.",
    storageNotice: "Bereiten Sie Arbeitsblätter, einen separaten Antwortbogen und Kopfhörer vor. Beim Schreiben im Browser werden Arbeits- und endgültige Antworten getrennt gespeichert.",
    setupLink: { label: "Leeren Antwortbogen öffnen und drucken", href: "antwortbogen.html" },
    readyNotice(task) {
      if (task.kind === "read") return "Sie haben 50 Minuten zum Lesen. Wählen Sie Papier oder die Eingabe als Bildschirmübung.";
      if (task.kind === "transfer") return "Halten Sie die Arbeitsfassung fest. Die Übertragungszeit beträgt zehn Minuten.";
      return "Beginnen Sie mit der Vorschau. Die Wiedergabe folgt danach.";
    },
    prepare: preparePaper,
    endTask: finishPaper,
    stopMedia: stopPlayback,
    describe: describePaper,
    review: PaperReceptiveReview.render,
    describeDraft(record) {
      if (!typed() || !record.firstPass) return [];
      return ["Erste Arbeitsfassung P3 · " + paperValues(record.task.items, record.firstPass)];
    },
    describeRun: () => [`- Durchführung · ${typed() ? "Bildschirmersatz" : run.mode === "paper" ? "Papier" : "noch nicht gewählt"}`],
    progressLabel: "Phasen abgeschlossen",
    completionNotice: "Laden Sie das Protokoll herunter und bewahren Sie vorhandene Arbeitsblätter und Antwortbögen auf.",
    finalNotes: "Dateinamen, Hörbarkeit, Unterbrechungen und weitere Bedingungen (optional)",
    nextSection: { label: "Weiter zu Schreiben und Sprechen", href: "../testdaf-paper-productive-run/index.html" },
  });
}
