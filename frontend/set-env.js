const fs = require('fs');
const path = require('path');

const apiUrl = process.env.NG_APP_API_URL || 'http://localhost:8000';
const content = `window.NG_APP_API_URL = '${apiUrl}';\n`;

const outputDir = path.join(__dirname, 'src', 'assets');
fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(path.join(outputDir, 'env.js'), content);
console.log(`Angular API URL configured: ${apiUrl}`);
