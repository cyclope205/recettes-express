export default [
  {
        files: ["**/*.js"],
        languageOptions: {
                ecmaVersion: 2022,
                sourceType: "script",
                globals: {
                          window: "readonly", document: "readonly", customElements: "readonly",
                          HTMLElement: "readonly", FileReader: "readonly", TextDecoder: "readonly",
                          localStorage: "readonly", fetch: "readonly", console: "readonly",
                          alert: "readonly", confirm: "readonly", setTimeout: "readonly",
                          clearTimeout: "readonly", Node: "readonly", Element: "readonly",
                          MutationObserver: "readonly", ResizeObserver: "readonly",
                          CustomEvent: "readonly", navigator: "readonly", Date: "readonly",
                          Intl: "readonly", Math: "readonly", JSON: "readonly", Promise: "readonly",
                                Event: "readonly", Blob: "readonly", MediaRecorder: "readonly", Image: "readonly"
                }
        },
        rules: {
                "no-undef": "error",
                "no-unused-vars": "warn"
        }
  }
  ];
