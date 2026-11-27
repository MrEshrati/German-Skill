"use strict";

const LearningCycles = (() => {
  const dates = typeof module !== "undefined" ? require("./results.js") : TestDaFResults;
  const actions = { repair: "Reparatur", check: "Unabhängiger Nachcheck", paused: "Zurückgestellt" };
  const conditions = { independent: "Nach eigener Angabe neu und selbstständig", familiar: "Bekannte Aufgabe oder mit Hilfe", unknown: "Bedingungen noch unklar" };
  const outcomes = { observed: "Zielhandlung beobachtet", needsWork: "Weiter üben", unobserved: "Beleg fehlt oder bleibt unklar" };
  const text = value => typeof value === "string";
  const nonempty = value => text(value) && Boolean(value.trim());
  const minutes = value => Number.isInteger(value) && value >= 0 && value <= 10080;

  function defaults() {
    return { cycles: [], planDate: dates.today() };
  }

  function checkSchedule(action, dueDate) {
    if (!Object.hasOwn(actions, action)) return "Wählen Sie einen gültigen nächsten Schritt.";
    if (dueDate !== "" && !dates.validDate(dueDate)) return "Der nächste Lerntermin ist ungültig.";
    if (action === "paused" && dueDate) return "Für einen zurückgestellten Zyklus bleibt der nächste Termin offen.";
    return "";
  }

  function checkEvent(event, earliest, asOf = dates.today()) {
    if (!event || !["repair", "check"].includes(event.kind) || !dates.validDate(event.date) || event.date < earliest || event.date > asOf) {
      return "Das tatsächliche Lerndatum muss ab dem letzten Eintrag liegen und darf nicht in der Zukunft liegen.";
    }
    if (!(event.minutes === null || minutes(event.minutes)) || !nonempty(event.note)) return "Halten Sie die tatsächliche Übung oder Beobachtung fest. Die Zeit kann offen bleiben.";
    if (event.kind === "repair") {
      if (event.task !== "" || event.artifact !== "" || event.conditions !== "" || event.freshness !== "" || event.outcome !== "" || event.miniForm !== "") {
        return "Ordnen Sie Angaben zur unabhängigen Überprüfung dem Nachcheck zu.";
      }
      return "";
    }
    if (!nonempty(event.task) || !nonempty(event.conditions) || !Object.hasOwn(conditions, event.freshness) || !Object.hasOwn(outcomes, event.outcome) ||
        !text(event.artifact) || !["", "A", "B", "C"].includes(event.miniForm)) {
      return "Benennen Sie die tatsächlich bearbeitete Aufgabe, die Bedingungen und die Beobachtung.";
    }
    if (event.outcome !== "unobserved" && !nonempty(event.artifact)) return "Geben Sie einen Beleg aus der ersten Antwort oder Aufnahme an.";
    return "";
  }

  function checkCycle(cycle, asOf = dates.today()) {
    if (!cycle || typeof cycle.id !== "string" || !/^[a-f0-9]{16}$/.test(cycle.id) || !dates.sections.includes(cycle.section) ||
        !dates.validDate(cycle.observedOn) || cycle.observedOn > asOf || !["", "A", "B", "C"].includes(cycle.originalMiniForm) ||
        !nonempty(cycle.goal) || !nonempty(cycle.evidence) || !nonempty(cycle.repair) ||
        !minutes(cycle.repairMinutes) || cycle.repairMinutes < 1 || !Array.isArray(cycle.events)) {
      return "Erfassen Sie Teil, tatsächliches Beobachtungsdatum, Originalbeleg, konkretes Lernziel und eine Reparaturübung mit Zeitbedarf.";
    }
    const scheduleIssue = checkSchedule(cycle.nextAction, cycle.dueDate);
    if (scheduleIssue) return scheduleIssue;
    let earliest = cycle.observedOn;
    const knownForms = new Set(cycle.originalMiniForm ? [cycle.originalMiniForm] : []);
    for (const event of cycle.events) {
      const issue = checkEvent(event, earliest, asOf);
      if (issue) return issue;
      if (event.kind === "check" && event.miniForm) {
        if (event.freshness === "independent" && knownForms.has(event.miniForm)) {
          return "Dieses Kurztraining ist im Lernzyklus bereits bekannt. Erfassen Sie den Nachcheck als vertraute Aufgabe.";
        }
        knownForms.add(event.miniForm);
      }
      earliest = event.date;
    }
    return "";
  }

  function validState(state) {
    if (!Array.isArray(state.cycles) || !dates.validDate(state.planDate)) return false;
    return state.cycles.every(cycle => !checkCycle(cycle)) && new Set(state.cycles.map(cycle => cycle.id)).size === state.cycles.length;
  }

  function forSection(state, section) {
    const planningDate = state.planDate || dates.today();
    const active = (state.cycles || []).filter(cycle => cycle.section === section && cycle.nextAction !== "paused").map(cycle => {
      const latestActual = cycle.events.at(-1)?.date || cycle.observedOn;
      const availableFrom = cycle.dueDate > latestActual ? cycle.dueDate : latestActual;
      return { cycle, availableFrom, due: availableFrom <= planningDate };
    });
    active.sort((a, b) => a.availableFrom.localeCompare(b.availableFrom) || a.cycle.observedOn.localeCompare(b.cycle.observedOn));
    return active[0];
  }

  function recordedExposure(state, form, section) {
    return (state.cycles || []).some(cycle => cycle.section === section &&
      (cycle.originalMiniForm === form || cycle.events.some(event => event.kind === "check" && event.miniForm === form)));
  }

  function lastObservation(cycle) {
    const last = cycle.events.at(-1);
    if (!last) return "Erster Befund erfasst";
    if (last.kind === "repair") return "Reparatur protokolliert";
    return `${outcomes[last.outcome]} · ${conditions[last.freshness]}`;
  }

  function eventText(event) {
    const start = `${event.date} · ${event.kind === "repair" ? actions.repair : "Nachcheck"}${event.minutes === null ? " · Zeit offen" : ` · ${event.minutes} Min.`}`;
    if (event.kind === "repair") return [start, event.note];
    return [start, `${outcomes[event.outcome]} · ${conditions[event.freshness]}`,
      `Aufgabe · ${event.task}${event.miniForm ? ` · Kurztraining ${event.miniForm}` : ""}`,
      `Bedingungen · ${event.conditions}`, `Originalbeleg · ${event.artifact || "Offen"}`, event.note];
  }

  return { actions, conditions, outcomes, defaults, checkSchedule, checkEvent, checkCycle, validState, forSection, recordedExposure, lastObservation, eventText };
})();

if (typeof module !== "undefined") module.exports = LearningCycles;
