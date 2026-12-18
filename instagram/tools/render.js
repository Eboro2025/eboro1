// Render Eboro Instagram designs to images or videos with the preinstalled Playwright.
//   node instagram/tools/render.js posts <designs.html> <outDir> post1,post2,story1
//   node instagram/tools/render.js reel  <reel.html>    <framesDir> <seconds>
// Each section id in designs.html is screenshotted to <outDir>/<id>.png.
// A reel page must define window.setTime(t); frames go to <framesDir>/f_0000.jpg at 30fps,
// then build the mp4 with:
//   ffmpeg -y -framerate 30 -i <framesDir>/f_%04d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -shortest \
//     -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -movflags +faststart out.mp4
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [mode, file, out, arg] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 2000 } });
  await page.goto('file://' + path.resolve(file));
  await page.waitForLoadState('networkidle');
  await page.evaluate(() => document.fonts.ready);
  if (mode === 'posts') {
    for (const id of arg.split(',')) {
      await page.locator('#' + id).screenshot({ path: path.join(out, id + '.png') });
    }
  } else if (mode === 'reel') {
    await page.setViewportSize({ width: 1080, height: 1920 });
    const fps = 30, frames = Math.round(Number(arg) * fps);
    for (let f = 0; f < frames; f++) {
      await page.evaluate(t => window.setTime(t), f / fps);
      await page.screenshot({ path: path.join(out, `f_${String(f).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 });
    }
  }
  await browser.close();
})();
