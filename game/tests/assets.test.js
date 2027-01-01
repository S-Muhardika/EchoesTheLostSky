import { test, expect } from 'vitest';
import { existsSync, readFileSync } from 'node:fs';
import m from '../public/art/manifest.json';
test('semua aset di manifest ada dan sheet cukup untuk animasi', () => {
  for (const f of [m.player.file, ...m.images.map((k) => `${k}.webp`)]) expect(existsSync(`public/art/${f}`), f).toBe(true);
  const png = readFileSync(`public/art/${m.player.file}`);
  const count = (png.readUInt32BE(16) / m.player.frame) * (png.readUInt32BE(20) / m.player.frame);
  for (const [, end] of Object.values(m.player.anims)) expect(end).toBeLessThan(count);
});
