// F0 stub — full rules in Phase 3 (ROADMAP 3.5).
// Isolation by SPACES (VISION §2.3 + §2.6.2), in BOTH directions:
//  - micro -> ../, root, shared/, sibling micros: BLOCKED
//  - shell -> internal code of micros/: BLOCKED
export default [
  {
    files: ["micros/**/*.{js,mjs}"],
    rules: {
      "no-restricted-imports": ["error", {
        patterns: [
          { group: ["../*", "../../../*"], message: "A micro must not reference outside its space (VISION §2.3)." },
          { group: ["*/shared/*"], message: "No runtime from shared/ (VISION §2.7)." },
          { regex: "^micros/(?!\\./)", message: "No imports from sibling micros (VISION §2.3)." }
        ]
      }]
    }
  },
  {
    files: ["*.js", "engine.js", "maintenance.js", "script.js"],
    rules: {
      "no-restricted-imports": ["error", {
        patterns: [
          { regex: "^micros/", message: "The shell must not import micro code: JSON over HTTP only (VISION §2.6.2)." }
        ]
      }]
    }
  }
];
