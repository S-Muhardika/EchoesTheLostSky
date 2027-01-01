export function nextAnim(current, playing, state) {
  if (state.name === 'rising') return 'jump';
  if (state.name === 'falling') return 'fall';
  if (current === 'fall' || (current === 'land' && playing)) return 'land';
  return Math.abs(state.vx) > 20 ? 'run' : 'idle';
}
export function animate(sprite, state) {
  sprite.setFlipX(state.facing < 0);
  const current = sprite.anims.currentAnim?.key;
  const key = nextAnim(current, sprite.anims.isPlaying, state);
  if (key === current) return;
  if (key === 'jump' || (key === 'land' && current === 'fall')) {
    const d = sprite.scene.add.image(sprite.x, sprite.y, 'dust').setAlpha(0.8);
    sprite.scene.tweens.add({ targets: d, alpha: 0, scaleX: 1.6, duration: 260, onComplete: () => d.destroy() });
  }
  sprite.play(key);
}
