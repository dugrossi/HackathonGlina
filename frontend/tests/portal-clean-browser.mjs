import assert from 'node:assert/strict';
import { chromium } from 'playwright';
const browser = await chromium.launch({headless:true});
try {
  for (const viewport of [{width:1280,height:800},{width:390,height:844}]) {
    const page = await browser.newPage({viewport});
    try {
      await page.goto('http://127.0.0.1:8765/');
      assert.equal(await page.locator('#walletDemoTitle, #walletDemoConnect, script[src="/wallet-demo.js"]').count(),0);
      assert.equal(await page.locator('footer.site-footer').count(),1);
      assert.equal(await page.locator('#mainContent').count(),1);
      assert.equal(await page.locator('footer a[href="#audit"]').count(),1);
    } finally { await page.close(); }
  }
  console.log('Portal sem card obsoleto; acesso à auditoria preservado em desktop e móvel');
} finally { await browser.close(); }
