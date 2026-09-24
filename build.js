const fs = require('fs');
const path = require('path');

const rootDir = __dirname;
const appDir = path.join(rootDir, 'app');
const publicDir = path.join(rootDir, 'public');

// Load site.js
const { pages, PAGE_META, phaseTwoContext } = require(path.join(appDir, 'static', 'js', 'site.js'));

// Read template
const templatePath = path.join(appDir, 'templates', 'page.html');
const templateHtml = fs.readFileSync(templatePath, 'utf8');

// Ensure public directories
fs.mkdirSync(publicDir, { recursive: true });
fs.mkdirSync(path.join(publicDir, 'static', 'css'), { recursive: true });
fs.mkdirSync(path.join(publicDir, 'static', 'js'), { recursive: true });

// Copy static assets
fs.copyFileSync(
  path.join(appDir, 'static', 'css', 'site.css'),
  path.join(publicDir, 'static', 'css', 'site.css')
);
fs.copyFileSync(
  path.join(appDir, 'static', 'js', 'site.js'),
  path.join(publicDir, 'static', 'js', 'site.js')
);

// Health check endpoint
const healthPayload = JSON.stringify({ status: 'ok', application: 'Enterprise PromptOps Explorer' }, null, 2);
fs.writeFileSync(path.join(publicDir, 'health'), healthPayload);
fs.writeFileSync(path.join(publicDir, 'health.json'), healthPayload);

// Generate pages
for (const [key, meta] of Object.entries(PAGE_META)) {
  const contentHtml = pages[key] ? `<div class="content">${pages[key]()}${phaseTwoContext && phaseTwoContext[key] ? phaseTwoContext[key] : ''}</div>` : '';
  
  let html = templateHtml
    .replace(/\{\{\s*title\s*\}\}/g, meta.title)
    .replace(/\{\{\s*subtitle\s*\}\}/g, meta.subtitle)
    .replace(/\{\{\s*page\s*\}\}/g, key)
    .replace('<div id="content"></div>', `<div id="content">${contentHtml}</div>`);

  // Set active class on corresponding nav link
  html = html.replace(`data-nav="${key}"`, `data-nav="${key}" class="active"`);

  const fileName = key === 'dashboard' ? 'index.html' : `${key}.html`;
  fs.writeFileSync(path.join(publicDir, fileName), html, 'utf8');
  console.log(`Generated public/${fileName}`);
}

// Clean up stale html files
const validFiles = new Set(Object.keys(PAGE_META).map(k => k === 'dashboard' ? 'index.html' : `${k}.html`));
for (const file of fs.readdirSync(publicDir)) {
  if (file.endsWith('.html') && !validFiles.has(file)) {
    fs.unlinkSync(path.join(publicDir, file));
    console.log(`Removed stale public/${file}`);
  }
}

console.log('Build completed successfully.');

