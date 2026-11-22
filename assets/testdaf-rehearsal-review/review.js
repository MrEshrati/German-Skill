"use strict";

const reportsInput = document.getElementById("reports");
const originalsInput = document.getElementById("originals");
const status = document.getElementById("status");
const attemptsSelect = document.getElementById("attempt");
const sectionList = document.getElementById("sections");
const attachmentList = document.getElementById("attachments");
const save = document.getElementById("save");
const requestedId = new URLSearchParams(window.location.search).get("attempt");
let attempts = new Map();
let chosen = new Map();
let reading = 0;

function append(parent, tag, text, className = "") {
  const element = document.createElement(tag);
  element.textContent = text;
  element.className = className;
  parent.append(element);
  return element;
}

function renderFiles(parent, label, names) {
  if (!names.length) return;
  append(parent, "p", label);
  const list = append(parent, "ul", "");
  for (const name of names) append(list, "li", name);
}

function filesForSelection() {
  return RehearsalReports.matchFiles([...chosen.values()], Array.from(originalsInput.files, file => file.name));
}

function showFiles() {
  attachmentList.replaceChildren();
  const files = filesForSelection();
  renderFiles(attachmentList, "Browseraufnahmen anhand des Dateinamens zugeordnet", files.matched);
  renderFiles(attachmentList, "Erwartete Browseraufnahmen fehlen in der Auswahl", files.missing);
  renderFiles(attachmentList, "Weitere Originale bitte selbst diesem Versuch zuordnen", files.manual);
  renderFiles(attachmentList, "Browseraufnahmen aus anderen Protokollen. Diese Dateinamen werden ausgelassen.", files.unrelated);
  if (!attachmentList.childElementCount) {
    append(attachmentList, "p", "Keine Originaldateien für diesen Versuch ausgewählt oder im Protokoll verzeichnet.");
  }
  const attempt = attempts.get(attemptsSelect.value);
  save.disabled = !attempt || !chosen.size ||
    [...attempt.sections].some(([section, reports]) => reports.length && !chosen.has(section));
}

function describe(report) {
  return `${report.checkpoint ? "Zwischenstand" : "Abschlussprotokoll"} · ${report.name}`;
}

function showAttempt() {
  sectionList.replaceChildren();
  chosen = new Map();
  const attempt = attempts.get(attemptsSelect.value);
  document.getElementById("selection").hidden = !attempt;
  if (!attempt) return;
  for (const [section, reports] of attempt.sections) {
    const row = append(sectionList, "div", "", "report-section");
    append(row, "h3", section);
    const preferred = RehearsalReports.preferred(reports);
    if (preferred) chosen.set(section, preferred);
    if (reports.length <= 1) {
      append(row, "p", preferred ? describe(preferred) : "Protokoll fehlt");
      continue;
    }
    const label = append(row, "label", "Protokoll für " + section, "field");
    const select = append(label, "select", "");
    append(select, "option", "Datei für diesen Abschnitt auswählen").value = "";
    reports.forEach((report, index) => append(select, "option", describe(report)).value = String(index));
    if (preferred) select.value = String(reports.indexOf(preferred));
    select.addEventListener("change", () => {
      if (select.value) chosen.set(section, reports[Number(select.value)]);
      else chosen.delete(section);
      showFiles();
    });
  }
  showFiles();
}

async function readReport(file) {
  try {
    return RehearsalReports.parse(file.name, await file.text());
  } catch {
    return { name: file.name, issue: "Datei konnte nicht gelesen werden" };
  }
}

reportsInput.addEventListener("change", async () => {
  const selection = ++reading;
  attempts = new Map();
  save.disabled = true;
  showAttempt();
  const rejected = document.getElementById("rejected");
  rejected.replaceChildren();
  status.textContent = "Protokolle werden gelesen.";
  const reports = await Promise.all(Array.from(reportsInput.files, readReport));
  if (selection !== reading) return;
  attempts = RehearsalReports.group(reports);
  attemptsSelect.replaceChildren();
  let matchingKey;
  for (const [key, attempt] of attempts) {
    append(attemptsSelect, "option", key).value = key;
    if (attempt.id === requestedId) matchingKey = key;
  }
  if (matchingKey) attemptsSelect.value = matchingKey;
  status.textContent = attempts.size > 1
    ? "Mehrere Versuche gefunden. Wählen Sie den Versuch für das Sammelprotokoll."
    : attempts.size === 1
      ? "Ein Versuch gefunden. Prüfen Sie die Abschnitte und Dateinamen."
      : "Wählen Sie Protokolle aus Digitaltraining 1 oder Papiertraining 1 mit einer gemeinsamen Versuchs-ID.";
  renderFiles(rejected, "Ausgelassene Protokolle", reports.filter(report => report.issue)
    .map(report => report.name + " · " + report.issue));
  showAttempt();
});

attemptsSelect.addEventListener("change", showAttempt);
originalsInput.addEventListener("change", showFiles);
save.addEventListener("click", () => {
  if (save.disabled) return;
  const attempt = attempts.get(attemptsSelect.value);
  const ordered = new Map([...attempt.sections.keys()].filter(section => chosen.has(section))
    .map(section => [section, chosen.get(section)]));
  const text = RehearsalReports.bundle(attempt, ordered, filesForSelection());
  const url = URL.createObjectURL(new Blob([text], { type: "text/markdown;charset=utf-8" }));
  const link = document.createElement("a");
  link.href = url;
  link.download = `testdaf-sammelprotokoll-${attempt.id}.md`;
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
