// Logika gerak murni (tanpa Phaser) agar bisa diuji. Dash/wall jump nanti jadi state baru di sini.
export const createState = () => ({ name: 'falling', vx: 0, vy: 0, coyote: 0, buffer: 0, facing: 1 });
const approach = (v, t, d) => (v < t ? Math.min(v + d, t) : Math.max(v - d, t));
export function step(s, input, sense, dtMs, cfg) {
  const dt = dtMs / 1000;
  const dir = (input.right.held ? 1 : 0) - (input.left.held ? 1 : 0);
  s.vx = approach(sense.vx, dir * cfg.speed, (dir ? cfg.accel : cfg.decel) * dt);
  if (dir) s.facing = dir;
  s.vy = sense.vy;
  const grounded = sense.onFloor && s.vy >= 0;
  s.coyote = grounded ? cfg.coyoteMs : Math.max(0, s.coyote - dtMs);
  s.buffer = input.jump.pressed ? cfg.bufferMs : Math.max(0, s.buffer - dtMs);
  if (s.buffer > 0 && s.coyote > 0) { s.vy = -cfg.jumpVelocity; s.buffer = 0; s.coyote = 0; }
  if (input.jump.released && s.vy < 0) s.vy *= cfg.jumpCut;
  s.name = s.vy < 0 ? 'rising' : grounded ? 'grounded' : 'falling';
  return s;
}
