import * as Phaser from 'phaser';
import { VIEW } from './config/index.js';
import { PreloadScene } from './scenes/PreloadScene.js';
import { WorldScene } from './scenes/WorldScene.js';
import { HudScene } from './scenes/HudScene.js';
const game = new Phaser.Game({
  type: Phaser.AUTO, parent: 'game', ...VIEW, backgroundColor: '#24364B',
  scale: { mode: Phaser.Scale.FIT, autoCenter: Phaser.Scale.CENTER_BOTH },
  physics: { default: 'arcade' }, input: { activePointers: 4 },
  scene: [PreloadScene, WorldScene, HudScene]
});
const pause = (p) => {
  game.events.emit('echoes:reset');
  if (p) game.loop.sleep(); else game.loop.wake();
};
document.addEventListener('visibilitychange', () => pause(document.hidden));
window.echoes = { game, pause };
