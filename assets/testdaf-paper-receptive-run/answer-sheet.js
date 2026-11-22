"use strict";

function add(tag, parent, text = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}

function sheet(title, groups, listening = false) {
  const section = add("section", document.getElementById("sheets"));
  add("h2", section, "Papiertraining 1 · " + title);
  add("p", section, "Datum oder Versuchskürzel __________________________________________");
  if (listening) {
    section.className = "listening-sheet";
    add("p", section, "P1 und P3 · kurze Antworten. P2 · R oder F angeben.");
  }
  const table = add("table", section);
  add("caption", table, "Endgültige Antworten");
  if (listening) {
    const columns = add("colgroup", table);
    for (let index = 0; index < 6; index++) add("col", columns);
  }
  const head = add("tr", add("thead", table));
  for (const group of groups) {
    add("th", head, group.title).scope = "col";
    add("th", head, group.title === "P2" ? "R/F" : "Antwort").scope = "col";
  }
  const body = add("tbody", table);
  for (let index = 0; index < Math.max(...groups.map(group => group.items.length)); index++) {
    const row = add("tr", body);
    for (const group of groups) {
      const item = group.items[index];
      add("th", row, item?.id || "—").scope = "row";
      const cell = add("td", row, item ? " " : "—");
      if (!item) cell.className = "empty";
    }
  }
  add("p", section, "Übertragung beendet um __________________");
}

if (window.PAPER_TASKS) {
  const [reading, , ...rest] = window.PAPER_TASKS;
  sheet("Leseverstehen", reading.groups.map((group, index) => ({ ...group, title: "Aufgabe " + (index + 1) })));
  sheet("Hörverstehen", rest.filter(task => task.kind === "listen").map(task => ({ ...task, title: task.step })), true);
  document.getElementById("print").addEventListener("click", () => window.print());
}
