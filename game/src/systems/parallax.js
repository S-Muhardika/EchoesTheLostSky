import { VIEW } from '../config/index.js';
export function createParallax(scene, layers = [['sky', 0.03, -13], ['far', 0.15, -12], ['mid', 0.4, -11], ['fore', 1.15, 5]]) {
  const sprites = layers.map(([key, f, depth]) =>
    [scene.add.tileSprite(0, 0, VIEW.width, VIEW.height, key).setOrigin(0).setScrollFactor(0).setDepth(depth), f]);
  return () => sprites.forEach(([s, f]) => { s.tilePositionX = scene.cameras.main.scrollX * f; });
}
