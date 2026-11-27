"use strict";

const TestDaFResults = (() => {
  const sections = ["Lesen", "Hören", "Schreiben", "Sprechen"];
  const levels = ["<3", 3, 4, 5];
  const kinds = { single: "Einzelprüfung", partial: "Offizieller Teilnachweis", combined: "Ausgestelltes kombiniertes Zertifikat" };
  const evidence = { learner: "Eigene Ergebnisangabe", report: "Offizieller Ergebnisbericht angegeben", certificate: "Zertifikat angegeben" };

  function defaults() {
    return { targets: Object.fromEntries(sections.map(section => [section, 4])), minimumFives: 0,
      examDate: "", targetReference: "", resultRecords: [], selectedResultId: "" };
  }

  function validDate(value) {
    if (typeof value !== "string" || !/^\d{4}-\d\d-\d\d$/.test(value) || value.startsWith("0000-")) return false;
    const date = new Date(value + "T00:00:00Z");
    return Number.isFinite(date.getTime()) && date.toISOString().slice(0, 10) === value;
  }

  function today() {
    const date = new Date();
    return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
  }

  function personalReference(source) {
    if (!source.trim()) return false;
    try {
      const url = new URL(source);
      const path = url.pathname.toLowerCase().replace(/\/$/, "");
      if (["testdaf.de", "www.testdaf.de"].includes(url.hostname) &&
          (/\/auswertung-des-|\/faq(?:\/|$)|verifikation-des-testdaf-zertifikats|\/agb$|muster/.test(path))) return false;
    } catch { /* A local filename or other personal reference is valid input. */ }
    return true;
  }

  function calendarMonthsAfter(value, months) {
    const date = new Date(value + "T00:00:00Z");
    const day = date.getUTCDate();
    date.setUTCDate(1);
    date.setUTCMonth(date.getUTCMonth() + months);
    const lastDay = new Date(date);
    lastDay.setUTCMonth(lastDay.getUTCMonth() + 1, 0);
    date.setUTCDate(Math.min(day, lastDay.getUTCDate()));
    return date.toISOString().slice(0, 10);
  }

  function checkRecord(record, asOf = today()) {
    if (!record || typeof record.id !== "string" || !/^[a-f0-9]{16}$/.test(record.id) || !["digital", "paper"].includes(record.format) ||
        !Object.hasOwn(kinds, record.kind) || !Object.hasOwn(evidence, record.evidence) || typeof record.source !== "string" ||
        !record.levels || !sections.every(section => record.levels[section] === null || levels.includes(record.levels[section]))) {
      return "Ergebnisformat oder TDN-Angaben sind ungültig.";
    }
    if (record.date !== "" && (!validDate(record.date) || record.date > asOf)) return "Das Ergebnisdatum muss ein gültiges, vergangenes oder heutiges Datum sein.";
    if (record.evidence !== "learner" && (!personalReference(record.source) || !record.date)) return "Geben Sie das Datum und einen persönlichen Dokument- oder Portalverweis an.";
    if (!sections.some(section => record.levels[section] !== null)) return "Tragen Sie mindestens ein berichtetes Prüfungsergebnis ein.";
    if (record.kind === "partial" && (record.evidence === "learner" || !sections.some(section => record.levels[section] === null))) {
      return "Ein offizieller Teilnachweis benötigt einen Dokumentverweis und mindestens einen ausstehenden Teil.";
    }
    const sittingDates = record.sectionDates;
    if (record.kind === "combined") {
      if (record.format !== "digital" || record.evidence !== "certificate" || !personalReference(record.source) || record.date < "2026-05-12" ||
          sections.some(section => record.levels[section] === null) || !sittingDates ||
          !sections.every(section => validDate(sittingDates[section]) && sittingDates[section] >= "2025-11-01" && sittingDates[section] <= record.date && sittingDates[section] <= asOf) ||
          new Set(sections.map(section => sittingDates[section])).size < 2) {
        return "Übertragen Sie ein bereits ausgestelltes kombiniertes digitales Zertifikat mit vier TDN-Angaben, Dokumentverweis und den jeweiligen Prüfungsterminen.";
      }
      const ordered = sections.map(section => sittingDates[section]).sort();
      // Match the existing checker only for a clear contradiction; exact issuer eligibility needs confirmation.
      if (ordered.at(-1) >= calendarMonthsAfter(ordered[0], 7)) return "Die angegebenen Prüfungstermine liegen deutlich zu weit auseinander. Prüfen Sie das ausgestellte Zertifikat.";
    } else if (sittingDates !== null) return "Einzelprüfungen und Teilnachweise verwenden ein Ergebnisdatum.";
    return "";
  }

  function validState(state) {
    if (!state.targets || !sections.every(section => [3, 4, 5].includes(state.targets[section])) ||
        !Number.isInteger(state.minimumFives) || state.minimumFives < 0 || state.minimumFives > 4 ||
        !(state.examDate === "" || validDate(state.examDate)) || typeof state.targetReference !== "string" ||
        !Array.isArray(state.resultRecords) || typeof state.selectedResultId !== "string") return false;
    const ids = state.resultRecords.map(record => record?.id);
    return new Set(ids).size === ids.length && state.resultRecords.every(record => !checkRecord(record)) &&
      (state.selectedResultId === "" || ids.includes(state.selectedResultId));
  }

  function selected(state) {
    return (state.resultRecords || []).find(record => record.id === state.selectedResultId);
  }

  function compare(record, targets, minimumFives) {
    const rows = sections.map(section => {
      const level = record?.levels[section] ?? null;
      return { section, target: targets[section], level,
        status: level === null ? "offen" : level === "<3" || level < targets[section] ? "unter Ziel" : "Ziel erreicht" };
    });
    const fives = rows.filter(row => row.level === 5).length;
    const missing = rows.filter(row => row.level === null).length;
    const distribution = fives >= minimumFives ? "Ziel erreicht" : fives + missing < minimumFives ? "unter Ziel" : "offen";
    const overall = rows.some(row => row.status === "unter Ziel") || distribution === "unter Ziel" ? "unter Ziel" :
      missing ? "offen" : "Ziel erreicht";
    return { rows, fives, missing, distribution, overall };
  }

  function labelLevel(value) {
    return value === null || value === undefined ? "Ausstehend" : value === "<3" ? "Unter TDN 3" : `TDN ${value}`;
  }

  function labelRecord(record) {
    return `${record.date || "Datum offen"} · ${record.format === "digital" ? "Digital" : "Papierbasiert"} · ${kinds[record.kind]}`;
  }

  return { sections, kinds, evidence, defaults, validDate, today, validState, checkRecord, selected, compare, labelLevel, labelRecord };
})();

if (typeof module !== "undefined") module.exports = TestDaFResults;
