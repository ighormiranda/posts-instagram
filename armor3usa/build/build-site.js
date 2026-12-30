// Builds armor3usa-site/: the Coming soon page as a self-contained static site (no files from other repos).
//   node armor3usa/build/build-site.js            # preview build (noindex)
//   node armor3usa/build/build-site.js --launch   # launch build for armor3usa.com (indexable)
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..'), OUT = path.join(ROOT, 'armor3usa-site');
const LAUNCH = process.argv.includes('--launch');
const RAW = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/';
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(path.join(OUT, 'assets', 'fonts'), { recursive: true });
let h = fs.readFileSync(path.join(ROOT, 'armor3usa', 'index.html'), 'utf8');
h = h.split(RAW + 'armor3-fonts/').join('/assets/fonts/').split(RAW + 'armor3-brand/').join('/assets/brand/').split(RAW + 'armor3usa/og.jpg').join('https://armor3usa.com/assets/og.jpg');
if (LAUNCH) h = h.replace(/<meta name="robots"[^>]*>\s*/, '');
if (!h.includes('rel="canonical"')) h = h.replace('</head>', '<link rel="canonical" href="https://armor3usa.com/">\n</head>');
if (h.includes('raw.githubusercontent')) throw new Error('external repo reference left');
fs.writeFileSync(path.join(OUT, 'index.html'), h);
fs.mkdirSync(path.join(OUT, 'assets', 'brand'), { recursive: true });
for (const f of ['simbolo-risk.svg', 'simbolo-academy.svg', 'wordmark-risk-creme.svg', 'favicon-risk-32.png', 'favicon-risk-180.png']) fs.copyFileSync(path.join(ROOT, 'armor3-brand', f), path.join(OUT, 'assets', 'brand', f));
for (const f of ['manrope.woff2', 'inter.woff2']) fs.copyFileSync(path.join(ROOT, 'armor3-fonts', f), path.join(OUT, 'assets', 'fonts', f));
fs.copyFileSync(path.join(ROOT, 'armor3usa', 'og.jpg'), path.join(OUT, 'assets', 'og.jpg'));
fs.writeFileSync(path.join(OUT, 'robots.txt'), LAUNCH ? 'User-agent: *\nAllow: /\nSitemap: https://armor3usa.com/sitemap.xml\n' : 'User-agent: *\nDisallow: /\n');
if (LAUNCH) fs.writeFileSync(path.join(OUT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://armor3usa.com/</loc></url></urlset>\n');
console.log((LAUNCH ? 'launch (indexable)' : 'preview (noindex)') + ' -> armor3usa-site/');
