// Stylelint config for the repo (modern .mjs format).
// Phase 3: block external @import and CSS variables shared across micros (VISION §2.3).
const config = {
  extends: ["stylelint-config-standard"],
  rules: {
    "at-rule-no-unknown": [true, { ignoreAtRules: [] }],
    "comment-empty-line-before": null
  }
};
export default config;
