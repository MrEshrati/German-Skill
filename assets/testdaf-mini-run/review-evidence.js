"use strict";

const MiniReviewEvidence = (() => {
  function finalPhase(attempt, section, label) {
    if (!attempt.end || !attempt.finished.has(section)) return undefined;
    return attempt.log.find(item => item.section === section && item.label === label &&
      ["Abgegeben", "Zeitlimit"].includes(item.outcome));
  }

  function playback(attempt, section, label, track, count) {
    return attempt.log.some(item => item.section === section && item.label === label && item.track === track &&
      item.outcome === "Wiedergabe beendet" && item.playStarts?.length === count && item.playEnds?.length === count &&
      item.playStarts.every((start, index) => start != null && item.playEnds[index] != null &&
        start <= item.playEnds[index] && (!index || item.playEnds[index - 1] <= start)));
  }

  return { finalPhase, playback };
})();

if (typeof module !== "undefined") module.exports = MiniReviewEvidence;
