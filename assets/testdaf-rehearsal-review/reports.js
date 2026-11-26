"use strict";

const RehearsalReports = (() => {
  const formats = {
    "Digitaltraining 1": [
      ["Lesen", "Leseprotokoll"], ["Hören", "Hörprotokoll"],
      ["Schreiben", "Schreibprotokoll"], ["Sprechen", "Sprechprotokoll"],
    ],
    "Papiertraining 1": [
      ["Lesen und Hören", "Lese- und Hörprotokoll"], ["Schreiben und Sprechen", "Schreib- und Sprechprotokoll"],
    ],
  };
  const recordingPattern = /^(digitaltraining-1|papiertraining-1)-sprechen-([a-f0-9]{16})-\d{4}-\d\d-\d\dT\d\d-\d\d-\d\d\.\d{3}Z-([DP][1-7])\.(webm|ogg|m4a|wav|mp3|audio)$/;
  const workingConditions = "## Arbeitsbedingungen und Vorwissen";

  function parse(name, text) {
    const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/);
    const heading = lines[0].match(/^# (Digitaltraining 1|Papiertraining 1) · (.+)$/);
    const section = heading && formats[heading[1]].find(([, title]) => title === heading[2])?.[0];
    if (!section || !lines.includes(workingConditions)) return { issue: "Protokoll nicht erkannt", name };
    const id = lines[2]?.match(/^- Versuchs-ID ([a-f0-9]{16})$/)?.[1];
    if (!id) return { issue: "Keine gemeinsame Versuchs-ID. Dieses Protokoll einzeln mit dem Coach teilen.", name };
    const start = lines[3]?.match(/^- Beginn (.+)$/)?.[1];
    const end = lines[4]?.match(/^- Ende (.+)$/)?.[1];
    if (!start || !end) return { issue: "Protokollkopf unvollständig", name };
    const format = heading[1];
    const digital = format === "Digitaltraining 1";
    const expectedSlug = digital ? "digitaltraining-1" : "papiertraining-1";
    const timestamp = start.replaceAll(":", "-");
    const recordings = [];
    if (section.includes("Sprechen")) {
      for (const line of lines.slice(5, lines.indexOf(workingConditions))) {
        if (!line.startsWith("- Aufnahmedatei ")) continue;
        const file = line.slice("- Aufnahmedatei ".length);
        const match = file.match(recordingPattern);
        if (match?.[1] === expectedSlug && match[2] === id && match[3][0] === (digital ? "D" : "P") &&
            file.startsWith(`${expectedSlug}-sprechen-${id}-${timestamp}-`)) recordings.push(file);
      }
    }
    return { name, text, format, id, section, start, end, checkpoint: end === "Offener Zwischenstand", recordings };
  }

  function group(reports) {
    const attempts = new Map();
    for (const report of reports) {
      if (report.issue) continue;
      const { format, id, section } = report;
      const key = `${format} · ${id}`;
      if (!attempts.has(key)) attempts.set(key, {
        id, format, sections: new Map(formats[format].map(([label]) => [label, []])),
      });
      attempts.get(key).sections.get(section).push(report);
    }
    return attempts;
  }

  function preferred(reports) {
    if (reports.length === 1) return reports[0];
    const finals = reports.filter(report => !report.checkpoint);
    return finals.length === 1 ? finals[0] : undefined;
  }

  function matchFiles(reports, filenames) {
    const expected = new Set(reports.flatMap(report => report.recordings));
    return {
      matched: [...expected].filter(name => filenames.includes(name)),
      missing: [...expected].filter(name => !filenames.includes(name)),
      manual: filenames.filter(name => !expected.has(name) && !recordingPattern.test(name)),
      unrelated: filenames.filter(name => !expected.has(name) && recordingPattern.test(name)),
    };
  }

  function fenced(text) {
    let size = 3;
    for (const match of text.matchAll(/~{3,}/g)) size = Math.max(size, match[0].length + 1);
    const fence = "~".repeat(size);
    return `${fence}\n${text}${text.endsWith("\n") ? "" : "\n"}${fence}`;
  }

  function bundle(attempt, chosen, files) {
    const lines = [
      `# Sammelprotokoll · ${attempt.format}`, "",
      `- Versuchs-ID ${attempt.id}`, "",
      "Die Protokolltexte stehen unten im Wortlaut. Originalaufnahmen und handschriftliche Seiten werden separat geteilt.", "",
      "## Stand der Protokolle", "",
    ];
    for (const section of attempt.sections.keys()) {
      const report = chosen.get(section);
      const state = report ? (report.checkpoint ? "Zwischenstand" : "Abschlussprotokoll") : "Protokoll fehlt";
      lines.push(`- ${section} · ${state}`);
    }
    lines.push("", "Ein Abschlussprotokoll kann Abbrüche oder unbearbeitete Aufgaben enthalten.", "",
      "## Dateien zur Übergabe", "");
    for (const [label, names] of [
      ["Browseraufnahmen anhand des Dateinamens zugeordnet", files.matched],
      ["Erwartete Browseraufnahmen fehlen in der Auswahl", files.missing],
      ["Weitere ausgewählte Originale zur manuellen Zuordnung", files.manual],
    ]) {
      if (names.length) lines.push(`### ${label}`, "", fenced(names.join("\n")), "");
    }
    if (!files.matched.length && !files.missing.length && !files.manual.length) {
      lines.push("Keine Originaldateien für diesen Versuch ausgewählt oder im Protokoll verzeichnet.", "");
    }
    for (const [section, report] of chosen) {
      lines.push(`## Originalprotokoll · ${section}`, "", fenced(report.text), "");
    }
    return lines.join("\n");
  }

  return { parse, group, preferred, matchFiles, bundle };
})();

if (typeof module !== "undefined") module.exports = RehearsalReports;
