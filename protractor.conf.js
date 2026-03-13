const useSelenium = process.env.USE_SELENIUM === 'true';

exports.config = {
  // When USE_SELENIUM=true the runner will use a Selenium server at
  // http://localhost:4444/wd/hub. Otherwise it uses directConnect to Chrome.
  directConnect: !useSelenium,
  seleniumAddress: useSelenium ? 'http://localhost:4444/wd/hub' : undefined,
  framework: 'jasmine',
  specs: ['e2e/specs/*.spec.js'],
  capabilities: {
    browserName: 'chrome'
  },
  jasmineNodeOpts: {
    defaultTimeoutInterval: 30000
  }
};
