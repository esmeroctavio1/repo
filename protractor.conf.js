exports.config = {
  directConnect: true,
  framework: 'jasmine',
  specs: ['e2e/specs/*.spec.js'],
  capabilities: {
    browserName: 'chrome'
  },
  jasmineNodeOpts: {
    defaultTimeoutInterval: 30000
  }
};
