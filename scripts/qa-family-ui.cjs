const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const base = 'http://127.0.0.1:4173';
async function checkLayout(page) {
  const metrics = await page.evaluate(() => [document.documentElement.clientWidth, document.documentElement.scrollWidth, getComputedStyle(document.body).fontFamily]);
  assert(metrics[1] <= metrics[0] + 2, page.url() + ' overflow ' + metrics);
  assert(metrics[2].includes('Malgun Gothic'), 'Keep family UI font is missing');
}
async function run() {
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const page = await browser.newPage({serviceWorkers:'block'});
    await page.route('**/*',route => new URL(route.request().url()).origin === base ? route.continue() : route.abort());
    for (const width of [390,768,1440]) {
      await page.setViewportSize({width,height:900});
      const response = await page.goto(base,{waitUntil:'domcontentloaded'});
      assert(response.ok());
      const logo = page.getByRole('img',{name:'KeepTrip',exact:true}).first();
      await logo.waitFor();
      assert(await logo.locator('path[d="M12 40V22a12 12 0 0 1 24 0v18"]').count());
      await checkLayout(page);
      const trip = page.getByRole('button',{name:/일정 보기$/}).first();
      await trip.click();
      await page.waitForURL('**/#trip=*');
      await checkLayout(page);
      await page.goBack();
      await page.getByRole('heading',{name:'나의 여행 일정'}).waitFor();
      console.log(width + 'px: logo, font, layout and navigation passed');
    }
  } finally { await browser.close(); }
}
run().catch(error => {console.error(error);process.exitCode=1});
