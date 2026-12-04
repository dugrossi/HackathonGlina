import assert from 'node:assert/strict';
import { chromium } from 'playwright';
const browser = await chromium.launch({headless:true});
try {
  for (const viewport of [{width:1280,height:800},{width:390,height:844}]) {
    const page = await browser.newPage({viewport});
    await page.goto('http://127.0.0.1:8765/');
    const status = page.locator('#walletDemoStatus');
    const connect = page.locator('#walletDemoConnect');
    const network = page.locator('#walletDemoNetwork');
    const disconnect = page.locator('#walletDemoDisconnect');
    assert.equal(await status.textContent(),'Desconectado');
    assert.equal(await network.isDisabled(),true);
    await connect.click();
    assert.match(await status.textContent(),/DEMO-001/);
    await network.click();
    assert.match(await status.textContent(),/Sepolia simulada/);
    assert.equal(await network.isDisabled(),true);
    await disconnect.click();
    assert.equal(await status.textContent(),'Desconectado');
    await connect.click();
    assert.match(await status.textContent(),/Rede de demonstração/);
    await page.close();
  }
  console.log('Simulador aprovado em navegador desktop e móvel');
} finally { await browser.close(); }
