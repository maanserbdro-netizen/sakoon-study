const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const out = path.join(root, 'www');

fs.mkdirSync(out, { recursive: true });
for (const file of ['index.html', 'sw.js', 'manifest.webmanifest', 'icon.svg', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png']) {
  fs.copyFileSync(path.join(root, file), path.join(out, file));
}
const vendorIn = path.join(root, 'vendor');
const vendorOut = path.join(out, 'vendor');
if (fs.existsSync(vendorIn)) {
  fs.mkdirSync(vendorOut, { recursive: true });
  for (const file of fs.readdirSync(vendorIn)) {
    fs.copyFileSync(path.join(vendorIn, file), path.join(vendorOut, file));
  }
}
console.log('Copied web assets to www/');
