// 导出防骗指南 logo 多格式 PNG（puppeteer 截图）
const path = require('path');
const fs = require('fs');
const PUPPETEER_DIR = 'D:/workspace/codegen-demo-target/wms_warehouse-web/node_modules';
const puppeteer = require(path.join(PUPPETEER_DIR, 'puppeteer-core'));

const ASSETS = 'C:/Users/xiayuhong/WorkBuddy/automation-2026-11-23-12-47-00/防骗指南/assets';
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

const jobs = [
  { svg: 'logo.svg',          png: 'logo.png',            w: 1280, h: 400 },
  { svg: 'logo-square.svg',   png: 'logo-128.png',        w: 128,  h: 128 },
  { svg: 'logo-square.svg',   png: 'logo-square.png',     w: 512,  h: 512 },
  { svg: 'social-preview.svg',png: 'social-preview.png',  w: 1200, h: 630 },
];

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--force-color-profile=srgb', '--hide-scrollbars'],
  });
  const page = await browser.newPage();
  for (const j of jobs) {
    const svg = fs.readFileSync(path.join(ASSETS, j.svg), 'utf8');
    const html = `<html><head><style>*{margin:0;padding:0}</style></head>
      <body><div style="width:${j.w}px;height:${j.h}px;overflow:hidden">${svg}</div></body></html>`;
    await page.setViewport({ width: j.w, height: j.h });
    await page.setContent(html, { waitUntil: 'domcontentloaded' });
    await new Promise(r => setTimeout(r, 300));
    await page.screenshot({ path: path.join(ASSETS, j.png), omitBackground: false });
    console.log('PNG OK:', j.png, `${j.w}x${j.h}`);
  }
  await browser.close();
  console.log('DONE');
})().catch(e => { console.error('FAIL:', e.message); process.exit(1); });
