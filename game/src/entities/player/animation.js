const APEX = 140, HARD_LANDING = 850;
const AIR = ['jump', 'apex', 'fall'];
export function nextAnim(current, playing, state, impact) {
  if (state.name !== 'grounded') return Math.abs(state.vy) < APEX ? 'apex' : state.vy < 0 ? 'jump' : 'fall';
  if (AIR.includes(current)) return impact > HARD_LANDING ? 'hard' : 'land';
  // Pose mendarat hanya visual: bergerak langsung memotongnya agar kontrol tetap responsif.
  const running = Math.abs(state.vx) > 20;
  if ((current === 'land' || current === 'hard') && playing && !running) return current;
  return running ? 'run' : 'idle';
}
export function animate(sprite, state) {
  sprite.setFlipX(state.facing < 0);
  const current = sprite.anims.currentAnim?.key;
  const key = nextAnim(current, sprite.anims.isPlaying, state, sprite.impact);
  if (state.name !== 'grounded') sprite.impact = state.vy;
  if (key === current) return;
  if ((key === 'jump' && !AIR.includes(current)) || key === 'land' || key === 'hard') {
    const d = sprite.scene.add.image(sprite.x, sprite.y, 'dust').setAlpha(0.8);
    sprite.scene.tweens.add({ targets: d, alpha: 0, scaleX: key === 'hard' ? 2.4 : 1.6, duration: 260, onComplete: () => d.destroy() });
  }
  sprite.play(key);
}
