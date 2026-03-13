# Protractor App (minimal scaffold)

This repository contains a minimal Protractor setup and a sample E2E spec.

Quick start

1. Install dependencies:

```bash
npm install
```

2. Run the tests (uses directConnect to Chrome):

```bash
npm run e2e
```

Notes

- Protractor is deprecated. This scaffold is provided for legacy/testing purposes.
- If you need a standalone Selenium server or other browsers, use `webdriver-manager` or set appropriate capabilities in `protractor.conf.js`.

Selenium server (optional)

1. Update the webdriver and start a local Selenium server:

```bash
npx webdriver-manager update
npx webdriver-manager start
```

2. Run Protractor against the Selenium server:

```bash
USE_SELENIUM=true npm run e2e
```

The configuration will use `seleniumAddress` when `USE_SELENIUM=true`.
