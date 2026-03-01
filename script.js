const fs = require('fs');
const https = require('https');
const path = require('path');

const jsonPath = 'C:/Users/Servidor/.gemini/antigravity/brain/5ad956c9-05d5-49dd-8992-cc33c7f6cd24/.system_generated/steps/41/output.txt';
const outDir = 'c:/Users/Servidor/Desktop/aprendarprogramar/Stitch_Screens/CodeForge_Academy_All';

if (!fs.existsSync(outDir)) {
    fs.mkdirSync(outDir, { recursive: true });
}

const data = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));

function download(url, dest) {
    return new Promise((resolve, reject) => {
        const file = fs.createWriteStream(dest);
        https.get(url, function(response) {
            response.pipe(file);
            file.on('finish', function() {
                file.close(resolve);
            });
        }).on('error', function(err) {
            fs.unlink(dest, () => {});
            reject(err);
        });
    });
}

function sanitize(str) {
    return str.replace(/[^a-z0-9]/gi, '_').toLowerCase();
}

async function run() {
    for (const screen of data.screens) {
        const title = sanitize(screen.title || screen.name);
        console.log('Downloading ' + title + '...');
        if (screen.htmlCode && screen.htmlCode.downloadUrl) {
            await download(screen.htmlCode.downloadUrl, path.join(outDir, title + '.html'));
        }
        if (screen.screenshot && screen.screenshot.downloadUrl) {
            await download(screen.screenshot.downloadUrl, path.join(outDir, title + '.png'));
        }
    }
    console.log('Done!');
}
run();
