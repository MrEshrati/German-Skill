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
