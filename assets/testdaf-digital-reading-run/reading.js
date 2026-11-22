"use strict";

function prepareReading(task) {
  button("Aufgabe starten", () => {
    screen(`D${task.number} · Bearbeiten`, "Lesen Sie das Material und geben Sie Ihre Antworten innerhalb der Zeit ab.");
    current.start = Date.now();
    current.stage = "answer";
    appendMarked(add("p", content), task.intro);
    const grid = add("div", content, "", "reading-grid");
    renderSource(add("section", grid, "", "reading-source"), task);
    renderAnswers(add("section", grid), task);
    countdown(task.duration, () => closeTask("Zeitlimit"));
    answerButtons();
  });
}

function appendMarked(parent, text) {
  text.split(/\*\*(.*?)\*\*/).forEach((piece, index) => {
    if (index % 2) add("strong", parent, piece);
    else parent.append(piece);
  });
}

function renderSource(section, task) {
  add("h2", section, "Material");
  for (const part of task.source) {
    if (part.startsWith("## ")) add("h3", section, part.slice(3));
    else appendMarked(add("p", section), part);
  }
  if (task.graph) {
    const record = current;
    const image = add("img", section);
    image.alt = task.graph.alt;
    image.addEventListener("error", () => {
      if (current !== record) return;
      record.graphUnavailable = true;
      image.hidden = true;
      add("p", section, "Die Grafik konnte nicht geladen werden. Die Werte stehen in der Tabelle.", "notice");
    });
    image.src = "../testdaf-digital-practice/" + task.graph.file;
  }
  if (task.table) renderTable(section, task.table);
  if (task.caption) add("p", section, task.caption, "notice");
}

function renderTable(section, [headings, ...rows]) {
  const table = add("table", add("div", section, "", "table"));
  const head = add("tr", add("thead", table));
  for (const label of headings) add("th", head, label).scope = "col";
  const body = add("tbody", table);
  for (const values of rows) {
    const row = add("tr", body);
    for (const value of values) add("td", row, value);
  }
}

function renderAnswers(section, task) {
  add("h2", section, "Antworten");
  const count = task.kind === "summary" ? add("p", section, "0 IDs ausgewählt", "answer-count notice") : null;
  if (count) count.setAttribute("role", "status");
  const list = add("ol", section, "", "reading-items");
  task.items.forEach((item, index) => {
    const row = add("li", list);
    const id = String(index + 1);
    if (task.kind === "summary") {
      const label = check(row, item[0], item[0] + " · " + item[1]);
      label.addEventListener("change", () => {
        count.textContent = `${Object.values(current.answers).filter(Boolean).length} IDs ausgewählt`;
      });
    } else if (task.kind === "multiple") {
      const [question, ...options] = item;
      renderQuestion(row, id, [task.number === 1 ? question : id + ". " + question, ...options]);
    } else {
      const numbered = task.kind === "offers" || task.kind === "groups";
      const label = add("label", row);
      const caption = add("span", label, numbered ? id + ". " + item : item);
      caption.id = "reading-label-" + id;
      const select = add("select", label);
      select.setAttribute("aria-labelledby", caption.id);
      add("option", select, "Antwort wählen").value = "";
      for (const option of labelsFor(task)) add("option", select, option).value = option;
      select.addEventListener("change", () => update(id, select.value));
    }
  });
}

function labelsFor(task) {
  switch (task.kind) {
    case "order": return ["A", "B", "C", "D", "E"];
    case "functions": return task.table.slice(1).map(([label]) => label);
    case "offers": return ["A", "B", "beide", "keines"];
    case "groups": return ["Sofortversand", "Bündelversand", "unbenutzt"];
  }
}

function describeReading(record) {
  const { task, answers } = record;
  const lines = [`- Zeitfenster ${task.duration} s`];
  if (record.graphUnavailable) lines.push("- Grafik nicht geladen. Die Datentabelle war verfügbar.");
  const heading = submitted(record) ? "Erste abgegebene Antworten" : "Erfasster Arbeitsstand";
  if (task.kind === "summary") {
    const selected = task.items.map(([id]) => id).filter(id => answers[id]);
    lines.push("", heading + " · " + (selected.join(", ") || "Keine Markierung"));
  } else if (task.kind === "groups") {
    const ids = Object.keys(answers);
    lines.push("", heading);
    for (const group of labelsFor(task)) {
      lines.push(`- ${group} · ${ids.filter(id => answers[id] === group).join(", ") || "—"}`);
    }
    const open = task.items.map((_, index) => String(index + 1)).filter(id => !answers[id]);
    lines.push(`- Ohne Zuordnung · ${open.join(", ") || "—"}`);
  } else {
    const fields = task.items.map((_, index) => `${index + 1}: ${answers[index + 1] || "—"}`);
    lines.push("", heading + " · " + fields.join(" · "));
  }
  return lines;
}

if (window.READING_TASKS) {
  const tasks = window.READING_TASKS;
  const minutes = tasks.reduce((total, task) => total + task.duration, 0) / 60;
  initDigitalSession({
    tasks,
    section: "Lesen",
    name: "Lesetraining",
    report: "Leseprotokoll",
    slug: "lesen",
    intro: `Sie bearbeiten die sieben Aufgaben aus Digitaltraining 1. Die Aufgabenzeit beträgt insgesamt ${minutes} Minuten.`,
    storageNotice: "Nach der Abgabe schließt sich die Aufgabe. Laden Sie Ihre Antworten nach der Übung herunter.",
    readyNotice: task => `Sie haben ${task.duration / 60} Minuten. Das Material erscheint, wenn Sie die Aufgabe starten.`,
    prepare: prepareReading,
    describe: describeReading,
    completionNotice: "Laden Sie das Leseprotokoll herunter.",
    finalNotes: "Hilfen, technische Unterbrechungen und weitere Bedingungen (optional)",
    nextSection: { label: "Weiter zum Hörtraining", href: "../testdaf-digital-listening-run/index.html" },
  });
}
