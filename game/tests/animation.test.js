import { test, expect } from 'vitest';
import { nextAnim } from '../src/entities/player/animation.js';
const s = (name, vy = 0, vx = 0) => ({ name, vy, vx });
test('urutan animasi udara dan mendarat', () => {
  expect(nextAnim('idle', true, s('rising', -600))).toBe('jump');
  expect(nextAnim('jump', false, s('rising', -50))).toBe('apex');
  expect(nextAnim('apex', true, s('falling', 500))).toBe('fall');
  expect(nextAnim('fall', true, s('grounded'), 700)).toBe('land');
  expect(nextAnim('fall', true, s('grounded'), 900)).toBe('hard');
  expect(nextAnim('hard', true, s('grounded'))).toBe('hard');
  expect(nextAnim('hard', true, s('grounded', 0, 300))).toBe('run');
});
