#!/usr/bin/env node
// Build a password-protected copy of the practice page for GitHub Pages.
// Usage: PAGE_PASSWORD='...' node az-104/encrypt.mjs <output-dir>
// The output is public, so anyone can try passwords offline: use a long random one.
import {readFileSync, writeFileSync, mkdirSync} from 'node:fs';
import {gzipSync} from 'node:zlib';
import {pbkdf2Sync, randomBytes, createCipheriv} from 'node:crypto';

const password = process.env.PAGE_PASSWORD, out = process.argv[2];
if (!out || !password || password.length < 16) {
  console.error("Usage: PAGE_PASSWORD='at least 16 characters' node az-104/encrypt.mjs <output-dir>");
  process.exit(1);
}
const read = f => readFileSync(new URL(f, import.meta.url), 'utf8');
const TAG = '<script src="data.js"></script>';
const html = read('index.html');
if (!html.includes(TAG)) throw new Error('data.js script tag not found in index.html');
const page = html.replace(TAG, () => `<script>${read('data.js')}</script>`);

const ITERATIONS = 600000;
const salt = randomBytes(16), iv = randomBytes(12);
const cipher = createCipheriv('aes-256-gcm', pbkdf2Sync(password.normalize('NFKC'), salt, ITERATIONS, 32, 'sha256'), iv);
const data = Buffer.concat([cipher.update(gzipSync(page)), cipher.final(), cipher.getAuthTag()]);
const payload = JSON.stringify({n: ITERATIONS, salt: salt.toString('base64'), iv: iv.toString('base64'), data: data.toString('base64')});
mkdirSync(out, {recursive: true});
writeFileSync(`${out}/index.html`, read('login.html').replace('"PAYLOAD"', () => payload));
writeFileSync(`${out}/.nojekyll`, '');
console.log(`wrote ${out}/index.html`);
