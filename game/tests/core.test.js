import { test, expect } from 'vitest';
import { createActions } from '../src/input/actions.js';
import { createState, step } from '../src/entities/player/controller.js';
import { PLAYER } from '../src/config/index.js';
const inp = (o = {}) => ({ left: {}, right: {}, jump: {}, ...o });
const air = { onFloor: false, vx: 0, vy: 10 }, floor = { onFloor: true, vx: 0, vy: 0 };
const press = inp({ jump: { pressed: true, held: true } });
test('coyote time', () => {
  for (const [wait, jumps] of [[80, true], [120, false]]) {
    const s = step(createState(), inp(), floor, 16, PLAYER);
    step(s, inp(), air, wait, PLAYER);
    expect(step(s, press, air, 1, PLAYER).vy < 0).toBe(jumps);
  }
});
test('jump buffer', () => {
  const s = step(createState(), press, air, 16, PLAYER);
  expect(step(s, inp(), floor, 50, PLAYER).vy).toBe(-PLAYER.jumpVelocity);
});
test('lompat pendek saat dilepas', () => {
  const s = step(createState(), inp({ jump: { released: true } }), { onFloor: false, vx: 0, vy: -500 }, 16, PLAYER);
  expect(s.vy).toBeCloseTo(-500 * PLAYER.jumpCut);
});
test('sumber input digabung, pressed hanya sekali', () => {
  const m = createActions();
  expect(m({}, { jump: true }).jump.pressed).toBe(true);
  expect(m({ jump: true }, {}).jump.pressed).toBe(false);
  expect(m({}, {}).jump.released).toBe(true);
});
