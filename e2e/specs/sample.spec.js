describe('Sample site', function() {
  it('should load Angular website and check title contains "Angular"', async function() {
    await browser.waitForAngularEnabled(false);
    await browser.get('https://angular.io');
    const title = await browser.getTitle();
    expect(title).toContain('Angular');
  });
});
