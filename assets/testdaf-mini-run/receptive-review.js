"use strict";

const MiniReceptiveReview = (() => {
  let keyRequest;

  function eligible(attempt, form) {
    if (!attempt.end || attempt.mode !== "digital") return [];

    const finalAnswers = (section, label) => {
      if (!attempt.finished.has(section)) return undefined;
      return attempt.log.find(item => item.section === section && item.label === label &&
        ["Abgegeben", "Zeitlimit"].includes(item.outcome) && Array.isArray(item.answer))?.answer;
    };
    const reading = finalAnswers(0, "Lesen · Text und Aussagen");
    const playback = attempt.log.some(item => item.label === "Hören · Beitrag" &&
      item.track === form.listening.track && item.outcome === "Wiedergabe beendet" && item.playEnds?.length === 1);
    const listening = playback ? finalAnswers(1, "Hören · Aussagen") : undefined;
    const result = [];
    if (reading) result.push({ section: "Lesen", answers: reading, statements: form.reading.items });
    if (listening) result.push({ section: "Hören", answers: listening, statements: form.listening.items });
    return result;
  }

  function compare(section, answers, key) {
    const listening = section === "Hören";
    const rows = key.map(([expected, evidence], index) => {
      const actual = listening ? answers.includes(index + 1) : answers[index] || "";
      return { expected, actual, evidence, correct: actual === expected };
    });
    if (!listening) return {
      summary: `${rows.filter(row => row.correct).length} von ${rows.length} Aussagen richtig eingeordnet.`,
      rows,
    };
    const hits = rows.filter(row => row.expected && row.actual).length;
    const extra = rows.filter(row => !row.expected && row.actual).length;
    const count = answers.length !== 2 ? ` Gefordert sind zwei Markierungen. Sie haben ${answers.length} gesetzt.` : "";
    const summary = `${hits} von 2 falschen Aussagen erkannt. Zusätzliche Markierungen · ${extra}.${count}`;
    return { summary, rows };
  }

  function loadKeys() {
    keyRequest ??= new Promise((resolve, reject) => {
      const script = document.createElement("script");
      script.src = "review-keys.js";
      script.addEventListener("load", () => {
        script.remove();
        if (window.MINI_RECEPTIVE_KEYS) resolve(window.MINI_RECEPTIVE_KEYS);
        else reject(new Error("Missing review keys"));
      }, { once: true });
      script.addEventListener("error", () => {
        script.remove();
        reject(new Error("Could not open review keys"));
      }, { once: true });
      document.head.append(script);
    }).catch(error => {
      keyRequest = undefined;
      throw error;
    });
    return keyRequest;
  }

  function add(parent, tag, text = "", className = "") {
    const node = document.createElement(tag);
    node.textContent = text;
    node.className = className;
    parent.append(node);
    return node;
  }

  function showReview(panel, review, key) {
    const { summary, rows } = compare(review.section, review.answers, key);
    const status = add(panel, "p", summary, "review-result");
    status.setAttribute("role", "status");
    const list = add(panel, "ol", "", "review-items");
    rows.forEach((row, index) => {
      const item = add(list, "li");
      add(item, "strong", review.statements[index]);
      const listening = review.section === "Hören";
      const answer = listening ? (row.actual ? "markiert" : "frei gelassen") : row.actual || "offengelassen";
      const solution = listening ? (row.expected ? "markieren" : "frei lassen") : row.expected;
      add(item, "p", `${row.correct ? "Richtig" : "Abweichung"} · Ihre Antwort ${answer} · Lösung ${solution}`);
      add(item, "p", row.evidence);
    });
  }

  function render(container, attempt, form, onReveal) {
    const reviews = eligible(attempt, form);
    if (!reviews.length) return;
    const region = add(container, "section", "", "receptive-review");
    const heading = add(region, "h2", "Selbstcheck");
    heading.id = "receptive-review-title";
    region.setAttribute("aria-labelledby", heading.id);
    add(region, "p", "Vergleichen Sie Ihre ersten Antworten mit den Lösungen dieser Übung. Das Protokoll hält fest, welche Lösungen Sie öffnen.", "notice");
    for (const review of reviews) {
      const panel = add(region, "div", "", "review-panel");
      let audible;
      if (review.section === "Hören") {
        const label = add(panel, "label", "", "check");
        audible = add(label, "input");
        audible.type = "checkbox";
        label.append("Ich habe den Hörtext vollständig und verständlich gehört.");
      }
      const reveal = add(panel, "button", "Lösungen für " + review.section + " öffnen", "quiet");
      reveal.type = "button";
      reveal.disabled = Boolean(audible);
      audible?.addEventListener("change", () => { reveal.disabled = !audible.checked; });
      const loading = add(panel, "p", "", "notice");
      loading.setAttribute("role", "status");
      loading.hidden = true;
      reveal.addEventListener("click", async () => {
        reveal.disabled = true;
        if (audible) audible.disabled = true;
        loading.hidden = false;
        loading.textContent = "Lösungen werden geladen.";
        try {
          const keys = (await loadKeys())[attempt.form];
          if (!panel.isConnected) return;
          if (keys?.materialId !== form.materialId) throw new Error("Review key does not match the delivered form");
          loading.hidden = true;
          showReview(panel, review, keys[review.section]);
          reveal.textContent = "Lösungen für " + review.section + " geöffnet";
          attempt.reviewed.set(review.section, new Date().toISOString());
          onReveal();
        } catch {
          if (!panel.isConnected) return;
          loading.textContent = "Die passenden Lösungen konnten nicht geladen werden. Öffnen Sie die Übung aus dem vollständigen Ordner.";
          if (audible) audible.disabled = false;
          reveal.disabled = false;
        }
      });
    }
  }

  return { eligible, compare, render };
})();

if (typeof module !== "undefined") module.exports = MiniReceptiveReview;
