(() => {
  if (location.origin !== "https://aviralvgoel.github.io" ||
      navigator.doNotTrack === "1" || navigator.globalPrivacyControl || navigator.webdriver) return;

  const endpoint = "https://portfolio-traffic.aviralvisheshgoel.chatgpt.site/api/count";
  const files = {
    "Aviral_Vishesh_Goel_CV.pdf": "cv",
    "masters-thesis.pdf": "thesis",
    "federated-fine-tuning.pdf": "tuning",
    "lecture-04.pdf": "lecture",
    "omd-presentation.pdf": "omd",
    "ds605-autumn-scribes.pdf": "autumn",
    "ds605-lecture-14.pdf": "ds605",
    "ds608-lecture-7.zip": "ds608"
  };

  function send(body) {
    fetch(endpoint, {
      method: "POST", credentials: "omit", referrerPolicy: "no-referrer",
      keepalive: true, body
    }).catch(() => {});
  }

  function source() {
    if (!document.referrer) return "direct";
    const host = new URL(document.referrer).hostname;
    if (host === location.hostname) return "direct";
    if (/(^|\.)google\.[a-z.]+$/.test(host)) return "google";
    if (/(^|\.)(linkedin\.com|lnkd\.in)$/.test(host)) return "linkedin";
    if (/(^|\.)github\.(com|io)$/.test(host)) return "github";
    if (/(^|\.)(bing\.com|duckduckgo\.com|search\.yahoo\.com|ecosia\.org)$/.test(host)) return "search";
    if (/(^|\.)(t\.co|x\.com|twitter\.com|facebook\.com|reddit\.com|instagram\.com)$/.test(host)) return "social";
    if (/\.(edu|ac\.[a-z]{2}|edu\.[a-z]{2})$/.test(host)) return "academic";
    return "other";
  }

  // The last activity time stays in this tab. Only a new-visit flag is sent.
  function touch() {
    try {
      const now = Date.now();
      const previous = Number(sessionStorage.getItem("lastActivity"));
      sessionStorage.setItem("lastActivity", String(now));
      return now - previous >= 1800000 ? 1 : 0;
    } catch { return 1; }
  }
  function start() {
    send("view:" + source() + ":" + touch());
    function onLink(event) {
      if (event.button !== 0 && event.button !== 1) return;
      const link = event.target.closest("a[href]");
      if (!link) return;
      touch();
      if (link.origin === location.origin && /\.(pdf|zip)$/i.test(link.pathname))
        send("file:" + (files[link.pathname.split("/").pop()] || "other"));
    }
    document.addEventListener("click", onLink);
    document.addEventListener("auxclick", onLink);
  }
  if (document.prerendering) document.addEventListener("prerenderingchange", start, {once:true});
  else start();
})();
