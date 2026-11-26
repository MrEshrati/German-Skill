"use strict";

const rehearsalKeyRequests = new Map();

function loadRehearsalKeys(path, getKeys) {
  if (!rehearsalKeyRequests.has(path)) {
    const request = new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = path;
      script.addEventListener("load", () => {
        script.remove();
        const keys = getKeys();
        if (keys) resolve(keys);
        else reject(new Error("Missing review keys"));
      }, { once: true });
      script.addEventListener("error", () => {
        script.remove();
        reject(new Error("Could not open review keys"));
      }, { once: true });
      document.head.append(script);
    }).catch(error => {
      rehearsalKeyRequests.delete(path);
      throw error;
    });
    rehearsalKeyRequests.set(path, request);
  }
  return rehearsalKeyRequests.get(path);
}

function addRehearsalReviewControl(panel, title, confirmations, load, show, wording = {
  name: "Lösungen",
  loading: "Lösungen werden geladen.",
  failure: "Die Lösungen konnten nicht geladen werden.",
}) {
  const controls = confirmations.map(text => {
    const label = add("label", panel, "", "check");
    const checkbox = add("input", label);
    checkbox.type = "checkbox";
    label.append(text);
    return checkbox;
  });
  const reveal = add("button", panel, `${wording.name} für ${title} öffnen`, "quiet");
  reveal.type = "button";
  reveal.disabled = controls.length > 0;
  for (const checkbox of controls) {
    checkbox.addEventListener("change", () => { reveal.disabled = !controls.every(input => input.checked); });
  }
  const status = add("p", panel, "", "notice");
  status.setAttribute("role", "status");
  status.hidden = true;

  reveal.addEventListener("click", async () => {
    reveal.disabled = true;
    for (const checkbox of controls) checkbox.disabled = true;
    status.hidden = false;
    status.textContent = wording.loading;
    try {
      const key = await load();
      if (!panel.isConnected) return;
      if (!key) throw new Error("Missing task key");
      show(key);
      status.hidden = true;
      reveal.textContent = `${wording.name} für ${title} geöffnet`;
    } catch {
      if (!panel.isConnected) return;
      status.textContent = wording.failure + " Öffnen Sie die Übung aus dem vollständigen Ordner.";
      for (const checkbox of controls) checkbox.disabled = false;
      reveal.disabled = false;
    }
  });
}

function showReviewMaterial(panel, task) {
  const material = add("details", panel);
  add("summary", material, "Aufgabenstellung und Quellen erneut ansehen");
  if (task.guidance) appendMarked(add("p", material), task.guidance);
  const showParts = parts => {
    for (const part of parts) {
      if (part.startsWith("## ")) add("h3", material, part.slice(3));
      else appendMarked(add("p", material), part);
    }
  };
  showParts(task.source);
  if (task.table) renderTable(material, task.table);
  if (task.caption) add("p", material, task.caption);
  showParts(task.following || []);
  return material;
}

function showReviewChecklist(panel, guide, review, changed, levels, noteText) {
  const list = add("ol", panel, "", "review-items");
  guide.checks.forEach((check, index) => {
    const item = add("li", list);
    add("strong", item, check.name);
    add("p", item, check.evidence);
    add("p", item, "Übung · " + check.repair);
    const label = add("label", item, "Selbstbeurteilung · " + check.name, "field");
    const select = add("select", label);
    for (const level of levels) add("option", select, level).value = level;
    select.addEventListener("change", () => {
      review.checks[index].status = select.value;
      changed();
    });
  });
  const priorityLabel = add("label", panel, "Meine Priorität für die nächste Übung", "field");
  const priority = add("select", priorityLabel);
  add("option", priority, "Noch offen").value = "";
  for (const check of guide.checks) add("option", priority, check.name).value = check.name;
  priority.addEventListener("change", () => {
    review.priority = priority.value;
    changed();
  });
  const noteLabel = add("label", panel, noteText, "field");
  const note = add("input", noteLabel);
  note.type = "text";
  note.addEventListener("input", () => {
    review.note = note.value;
    changed();
  });
}
