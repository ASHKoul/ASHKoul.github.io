(() => {
  const captions = {
    echo: "Direct and reflected arrivals contribute evidence for a target.",
    channel: "As the surface moves, the reflected path changes length.",
    range: "Three range constraints narrow the possible transmitter location.",
    clock: "A common LTE timing reference reveals offsets between sensor clocks.",
    delay: "Reweighting sharpens peaks in the group-delay-based bearing spectrum.",
    residual: "Removing one estimated source reveals a weaker residual component.",
    speech: "Sparse reconstruction recovers a speech waveform from selected samples.",
    separation: "Two nearby arrival directions emerge from a broad response.",
    noise: "Reweighting suppresses spurious peaks around a weak source.",
    sparse: "A sparse estimate concentrates on a source in a 3D search grid.",
  };
  const generated = {
    track: "A sequence of underwater position estimates forms a target track.",
    range: "Range measurements from three sensors constrain the source position.",
    echo: "Direct and reflected paths reach a receiver at different times.",
    clock: "Sensor timing offsets shrink against a shared reference.",
    signal: "Illustrative signal propagation between a transmitter and receiver.",
  };
  function caption(key) {
    return Object.hasOwn(captions, key)
      ? captions[key]
      : /^auto-(track|range|echo|clock|signal)-[a-f0-9]{8}$/.test(key)
        ? generated[key.split("-")[1]]
        : null;
  }
  const teal = "#207252",
    gold = "#bf612a",
    dim = "#819791",
    white = "#233e34";
  const { sin, cos, exp, PI, hypot } = Math;
  function frame(key, t) {
    let html = "";
    const path = (d, c = dim, o = 1) => (html += '<path d="' + d + '" stroke="' + c + '" opacity="' + o + '"/>');
    const dot = (x, y, r = 3, c = teal, fill = c, o = 1) =>
      (html += '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" stroke="' + c + '" fill="' + fill + '" opacity="' + o + '"/>');
    const label = (x, y, s) => (html += '<text x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>");
    function curve(f, c, start = 30, end = 450, o = 1) {
      let d = "";
      for (let x = start; x <= end; x += 2) d += (x === start ? "M" : "L") + x + " " + f(x).toFixed(2);
      path(d, c, o);
    }
    const peak = (x, a, w) => exp(-(((x - a) / w) ** 2));
    const pulse = (x, y) => {
      dot(x, y, 9, gold, "none", 0.52);
      dot(x, y, 3, gold);
    };
    if (key.startsWith("auto-")) {
      const [, topic, hash] = key.split("-");
      const phase = (parseInt(hash, 16) / 4294967296) * 2 * PI;
      const y = (x) => 95 + 34 * sin(x / 86 + phase);
      if (topic === "track") {
        label(240, 23, "Underwater tracking");
        path("M20 40 H460");
        const end = 40 + 400 * t;
        curve(y, teal, 40, end);
        for (let x = 40; x <= end; x += 40) dot(x, y(x), 3, teal);
        pulse(end, y(end));
      } else if (topic === "range") {
        const x = 232 + 22 * sin(phase);
        for (const [a, b] of [
          [169, 112],
          [254, 56],
          [304, 119],
        ]) {
          dot(a, b);
          dot(a, b, t * hypot(x - a, 94 - b), teal, "none");
        }
        if (t > 0.92) pulse(x, 94);
      } else if (topic === "clock") {
        for (let i = 0; i < 3; i++) {
          const offset = 30 * sin(i + phase) * (1 - t);
          for (let x = 60; x <= 420; x += 60) path("M" + (x + offset) + " " + (40 + i * 52) + "v20", teal);
        }
      } else {
        const h = 100 + 14 * sin(phase);
        path("M30 33H450");
        for (const mid of topic === "echo" ? [h, 33] : [h]) {
          path("M48 " + h + "L240 " + mid + "L432 " + h, dim);
          const u = Math.min(1, (t * 1.1 * 192) / hypot(192, h - mid));
          pulse(48 + 384 * u, h + (mid - h) * (1 - Math.abs(2 * u - 1)));
        }
        label(67, 155, "Source");
        label(409, 155, "Receiver");
      }
      return html;
    }
    if (key === "echo" || key === "channel") {
      const surface = key === "channel" ? 36 + 17 * sin(2 * PI * t) : 30;
      curve((x) => surface + 2 * sin((x - 240) / 16), dim, 0, 480);
      path("M0 158H480");
      label(240, surface - 9, "Surface");
      label(240, 177, "Seabed");
      for (const y of [94, surface, 158]) {
        let c = y === 94 ? gold : teal;
        path("M44 94L240 " + y + "L436 94", c, 0.65);
        const u = Math.min(1, (t * 1.12 * 196) / hypot(196, y - 94));
        dot(44 + 392 * u, 94 + (y - 94) * (1 - Math.abs(2 * u - 1)), 4, c);
      }
      dot(44, 94, 5, white);
      pulse(436, 94);
      label(44, 73, "Sonar");
      label(436, 73, "Target");
      if (key === "echo") for (let i = 1; i <= 3; i++) dot(436, 94, 11 + i * 23 * (1 - t), gold, "none", 0.55);
      else label(240, 86, "Direct path");
    } else if (key === "range") {
      for (const [x, y] of [
        [145, 115],
        [282, 47],
        [322, 132],
      ]) {
        const r = hypot(x - 232, y - 99);
        dot(x, y);
        dot(x, y, r, dim, "none", 0.5);
        dot(x, y, r * t, teal, "none");
      }
      label(83, 28, "Sensor ranges");
      if (t > 0.88) pulse(232, 99);
    } else if (key === "clock") {
      for (let i = 0; i < 3; i++) {
        const y = 52 + i * 48;
        label(54, y, "Node " + (i + 1));
        path("M100 " + y + "H450");
        for (let j = 0; j < 5; j++) {
          const x = 135 + j * 70;
          path("M" + x + " " + (y - 30) + "v36", gold, 0.6);
          path("M" + (x + [20, -13, 28][i] * (1 - t)) + " " + y + "v-22h7v22", teal);
        }
      }
      label(237, 17, "LTE timing reference");
    } else if (key === "speech") {
      const wave = (x) => sin(x * 0.35) * (0.55 + 0.4 * sin(x * 0.049)) * 30 + 7 * cos(x * 0.79);
      label(112, 22, "Selected samples");
      label(122, 111, "Reconstructed speech");
      path("M30 54H450M30 144H450");
      for (let x = 30; x < 450; x += 13) dot(x, 54 - wave(x), 1.7, gold);
      curve((x) => 144 - wave(x), teal, 30, 30 + 420 * t);
    } else if (key === "sparse") {
      for (let i = -2; i <= 2; i++)
        for (let j = -2; j <= 2; j++)
          for (let k = -2; k <= 2; k++) {
            const x = 240 + i * 39 - j * 22,
              y = 91 + i * 6 + j * 9 - k * 20;
            const d = (i - 1) ** 2 + (j + 1) ** 2 + k * k;
            dot(x, y, 1 + 5 * exp(-d / (9 - 8.8 * t)), teal, teal, 0.29 + 0.65 * exp(-d / (8 - 7.8 * t)));
          }
      pulse(301, 88);
      label(80, 24, "3D search grid");
    } else {
      for (let y = 44; y < 150; y += 34) path("M30 " + y + "H450", dim, 0.23);
      path("M30 27V148H450");
      label(240, 174, key === "residual" ? "Candidate location" : "Arrival direction");
      const profiles = {
        delay: (x, u) => peak(x, 153, 48 - 35 * u) + 0.73 * peak(x, 328, 52 - 38 * u),
        residual: (x, u) => (1 - u) * peak(x, 166, 22) + 0.38 * peak(x, 324, 16),
        separation: (x, u) => 0.53 * (peak(x, 212, 51 - 39 * u) + peak(x, 268, 51 - 39 * u)) * (1 + 0.7 * u),
        noise: (x, u) => 0.64 * peak(x, 281, 23 - 10 * u) + ((0.45 - 0.42 * u) * (sin(0.17 * x) + cos(0.11 * x) + 2)) / 4,
      };
      const f = (u) => (x) => 144 - 104 * profiles[key](x, u);
      curve(f(0), dim);
      curve(f(t), teal);
      for (const x of { delay: [153, 328], residual: [324], separation: [212, 268], noise: [281] }[key]) dot(x, f(t)(x), 3, gold);
      label(107, 21, { delay: "Group delay", residual: "Residual energy", separation: "Source response", noise: "Low SNR" }[key]);
    }
    return html;
  }
  if (typeof document === "undefined" && typeof module !== "undefined") {
    module.exports = { frame, caption };
    return;
  }
  document.querySelectorAll(".paper-scene").forEach((el) => {
    const key = el.dataset.scene;
    if (!caption(key)) return;
    el.innerHTML =
      '<svg viewBox="0 0 480 186" fill="none" role="img" aria-label="Schematic. ' +
      caption(key) +
      '"></svg><button type="button">' +
      "&#8635; Replay</button>";
    const [svg, button] = el.children;
    const details = el.nextElementSibling;
    button.setAttribute("aria-label", "Replay animation for " + details.querySelector("h3").textContent);
    if (!el.closest(".featured-paper")) {
      const description = document.createElement("p");
      description.className = "scene-caption";
      description.textContent = caption(key);
      details.append(description);
    }
    let id;
    const draw = (t) => (svg.innerHTML = frame(key, t));
    function play() {
      cancelAnimationFrame(id);
      const start = performance.now();
      function tick(now) {
        const t = Math.max(0, Math.min(1, (now - start) / 3900));
        draw(t * t * (3 - 2 * t));
        if (t < 1) id = requestAnimationFrame(tick);
      }
      tick(start);
    }
    draw(1);
    button.onclick = play;
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
      const observer = new IntersectionObserver(
        (entries) => {
          if (entries[0].isIntersecting) {
            observer.disconnect();
            play();
          }
        },
        { threshold: 0.45 }
      );
      observer.observe(el);
    }
  });
})();
