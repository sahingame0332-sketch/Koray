// Renders index.html frame-by-frame to MP4.  Usage:
//   node export.js [WIDTHxHEIGHT] [out.mp4] [TEXT]
// e.g. node export.js 1080x1920 koray-logo-dikey.mp4 KORAY
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
(async () => {
  const [w, h] = (process.argv[2] || '1080x1920').split('x').map(Number);
  const out = path.resolve(process.argv[3] || `koray-logo-${w}x${h}.mp4`);
  const text = process.argv[4] || 'KORAY';
  const FPS = 30, dir = fs.mkdtempSync(path.join(os.tmpdir(), 'logo-'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.goto('file://' + path.join(__dirname, 'index.html') + `?capture&clean&text=${encodeURIComponent(text)}`);
  await page.waitForFunction('window.ready === true', null, { timeout: 15000 });
  const total = Math.round(await page.evaluate('DURATION') * FPS);
  for (let i = 0; i < total; i++) {
    await page.evaluate(t => renderAt(t), i / FPS);
    await page.screenshot({ path: path.join(dir, `f${String(i).padStart(4, '0')}.png`) });
  }
  await browser.close();
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', String(FPS), '-i', path.join(dir, 'f%04d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', '-movflags', '+faststart', out]);
  fs.rmSync(dir, { recursive: true });
  console.log('wrote', out, total, 'frames');
})();
