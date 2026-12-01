(() => {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Mobile navigation
  const menuToggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#primary-nav");

  if (menuToggle && nav) {
    menuToggle.addEventListener("click", () => {
      const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
      menuToggle.setAttribute("aria-expanded", String(!isOpen));
      menuToggle.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
      nav.classList.toggle("is-open", !isOpen);
    });

    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        menuToggle.setAttribute("aria-expanded", "false");
        menuToggle.setAttribute("aria-label", "Open navigation");
        nav.classList.remove("is-open");
      });
    });
  }

  // Reveal content only when motion is allowed.
  const revealItems = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reducedMotion) {
    const observer = new IntersectionObserver((entries, currentObserver) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          currentObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -36px 0px" });

    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  // Hero parallax: deliberately restrained and disabled for reduced-motion users.
  const heroVisual = document.querySelector(".hero-visual");
  const hero = document.querySelector(".hero");
  if (hero && heroVisual && !reducedMotion && window.matchMedia("(pointer: fine)").matches) {
    hero.addEventListener("pointermove", (event) => {
      const bounds = hero.getBoundingClientRect();
      const x = (event.clientX - bounds.left) / bounds.width - 0.5;
      const y = (event.clientY - bounds.top) / bounds.height - 0.5;
      heroVisual.style.setProperty("--hero-x", (x * 8).toFixed(2) + "px");
      heroVisual.style.setProperty("--hero-y", (y * 6).toFixed(2) + "px");
    });
    hero.addEventListener("pointerleave", () => {
      heroVisual.style.setProperty("--hero-x", "0px");
      heroVisual.style.setProperty("--hero-y", "0px");
    });
  }

  // Architecture node inspector.
  const stageData = {
    vault: {
      index: "STAGE 01",
      title: "Signal Vault",
      description: "The planned ingress boundary for hardware-aligned capture, bounded buffering and source metadata. Preserve the signal before changing it.",
      responsibility: "Capture · Buffer · Timestamp"
    },
    weave: {
      index: "STAGE 02",
      title: "Flow Weave",
      description: "The planned transformation layer for ordered, seed-deterministic operations and composable processing chains.",
      responsibility: "Transform · Compose · Replay"
    },
    probe: {
      index: "STAGE 03",
      title: "Iron Probe",
      description: "The planned adjudication boundary for contracts, workload constraints and machine-readable validation evidence.",
      responsibility: "Validate · Measure · Record"
    },
    output: {
      index: "STAGE 04",
      title: "Output Core",
      description: "The planned manifest and release boundary. Deliver output with its configuration, provenance and verification context.",
      responsibility: "Manifest · Persist · Attribute"
    }
  };

  const stageButtons = document.querySelectorAll(".pipeline-node");
  stageButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const selected = button.dataset.stage;
      const stage = stageData[selected];
      if (!stage) return;

      stageButtons.forEach((item) => {
        const active = item === button;
        item.classList.toggle("is-active", active);
        item.setAttribute("aria-pressed", String(active));
      });

      document.querySelector("#stage-index").innerHTML = stage.index + " <span>/</span> 04";
      document.querySelector("#stage-title").textContent = stage.title;
      document.querySelector("#stage-description").textContent = stage.description;
      document.querySelector("#stage-responsibility").textContent = stage.responsibility;
    });
  });

  // Deterministic illustrative signal. This is a visual model, not audio processing.
  const wavePath = document.querySelector("#wave-path");
  const waveGhost = document.querySelector("#wave-ghost");
  const waveArea = document.querySelector("#wave-area");
  const intensity = document.querySelector("#transform-range");
  const rangeValue = document.querySelector("#range-value");
  const modelStatus = document.querySelector("#model-status");
  const modeButtons = document.querySelectorAll(".mode-button");

  const rawSamples = Array.from({ length: 181 }, (_, index) => {
    const t = index / 180;
    const base = Math.sin(t * Math.PI * 13.4) * 0.36;
    const harmonic = Math.sin(t * Math.PI * 37.2 + 0.7) * 0.19;
    const texture = Math.sin(index * 12.9898 + 4.141) * 0.13;
    const pulse = Math.sin(t * Math.PI * 3.2) * 0.13;
    return base + harmonic + texture + pulse;
  });

  const modes = {
    raw: { label: "RAW SIGNAL · UNALTERED", stage: "01 / 03" },
    weave: { label: "FLOW WEAVE · TRANSFORMED", stage: "02 / 03" },
    output: { label: "OUTPUT CORE · NORMALIZED", stage: "03 / 03" }
  };
  let selectedMode = "raw";

  function smooth(values, radius) {
    return values.map((_, index) => {
      let sum = 0;
      let count = 0;
      for (let offset = -radius; offset <= radius; offset += 1) {
        const sample = values[index + offset];
        if (sample !== undefined) {
          sum += sample;
          count += 1;
        }
      }
      return sum / count;
    });
  }

  function buildSignal() {
    if (!wavePath || !intensity) return;
    const amount = Number(intensity.value) / 100;
    const smoothed = smooth(rawSamples, 3);
    const values = rawSamples.map((sample, index) => {
      if (selectedMode === "raw") return sample;
      if (selectedMode === "weave") {
        return sample * (1 - amount * 0.55) + smoothed[index] * amount * 0.55;
      }
      const mixed = sample * (1 - amount * 0.6) + smoothed[index] * amount * 0.6;
      const drive = 1 + amount * 4.2;
      return Math.tanh(mixed * drive) / Math.tanh(drive);
    });

    const makePath = (samples) => samples.map((value, index) => {
      const x = (index / (samples.length - 1)) * 720;
      const y = 90 - value * 68;
      return (index === 0 ? "M" : "L") + x.toFixed(2) + " " + y.toFixed(2);
    }).join(" ");

    const main = makePath(values);
    const ghost = makePath(rawSamples);
    wavePath.setAttribute("d", main);
    waveGhost.setAttribute("d", ghost);
    waveArea.setAttribute("d", main + " L720 90 L0 90 Z");
    rangeValue.value = Math.round(amount * 100) + "%";
    rangeValue.textContent = Math.round(amount * 100) + "%";
    modelStatus.textContent = modes[selectedMode].label;
    const switchLabel = document.querySelector(".control-label span");
    if (switchLabel) switchLabel.textContent = modes[selectedMode].stage;
  }

  modeButtons.forEach((button) => {
    button.addEventListener("click", () => {
      selectedMode = button.dataset.mode;
      modeButtons.forEach((item) => {
        const active = item === button;
        item.classList.toggle("is-selected", active);
        item.setAttribute("aria-pressed", String(active));
      });
      buildSignal();
    });
  });

  if (intensity) intensity.addEventListener("input", buildSignal);
  buildSignal();
})();
