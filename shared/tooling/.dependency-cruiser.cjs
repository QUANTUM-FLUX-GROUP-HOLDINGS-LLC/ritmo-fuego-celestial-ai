// F0 stub — dependency rules between spaces: shell / micros / shared.
// Phase 3: forbidden rules + orphans; runs in CI (ci-global.yml).
module.exports = {
  forbidden: [
    {
      name: "micro-to-micro",
      severity: "error",
      comment: "A micro must not depend on another micro (VISION §2.3).",
      from: { path: "^micros/[^/]+" },
      to: { path: "^micros/(?!$from)[^/]+" }
    },
    {
      name: "micro-outside-its-space",
      severity: "error",
      comment: "A micro must not import runtime from shared/ or the root (VISION §2.3, §2.7).",
      from: { path: "^micros/" },
      to: { path: "^(shared/|(shell|health(-monitor)?|index)\\.js$)" }
    },
    {
      name: "shell-to-micro",
      severity: "error",
      comment: "The shell must not import micro code: JSON over HTTP only (VISION §2.6.2).",
      from: { pathNot: "^micros/" },
      to: { path: "^micros/" }
    }
  ]
};
