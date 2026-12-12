// يجهّز مشروع أندرويد: ينسخ ملفات الويب ومكتبة pdf.js إلى www ثم يضيف المنصة
const fs = require('fs');
const path = require('path');
const cp = require('child_process');

fs.mkdirSync('www', { recursive: true });
for (const f of ['index.html', 'manifest.json', 'icon.png']) {
  fs.copyFileSync(f, path.join('www', f));
}
const lib = 'node_modules/pdfjs-dist/build';
for (const f of ['pdf.min.js', 'pdf.worker.min.js']) {
  fs.copyFileSync(path.join(lib, f), path.join('www', f));
}

if (!fs.existsSync('android')) cp.execSync('npx cap add android', { stdio: 'inherit' });

const mf = 'android/app/src/main/AndroidManifest.xml';
let xml = fs.readFileSync(mf, 'utf8');
if (!xml.includes('supportsRtl')) xml = xml.replace('<application', '<application android:supportsRtl="true"');
fs.writeFileSync(mf, xml);
console.log('Android project ready');
