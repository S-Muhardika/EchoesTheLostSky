import { createActions } from './actions.js';
export const BUTTONS = [
  { action: 'left', x: 120, y: 600, label: '◀' },
  { action: 'right', x: 290, y: 600, label: '▶' },
  { action: 'jump', x: 1150, y: 590, label: 'Lompat' }];
export const RADIUS = 75;
export class InputSystem {
  constructor(scene) {
    this.scene = scene;
    this.keys = scene.input.keyboard.addKeys('A,D,LEFT,RIGHT,SPACE');
    this.merge = createActions();
    // Tombol/jari yang ditahan saat pause atau kehilangan fokus tidak boleh "nyangkut".
    const reset = () => {
      scene.input.keyboard.resetKeys();
      for (const p of scene.input.manager.pointers) p.reset();
    };
    scene.game.events.on('blur', reset).on('echoes:reset', reset);
    scene.events.once('shutdown', () => scene.game.events.off('blur', reset).off('echoes:reset', reset));
  }
  read() {
    const k = this.keys;
    const keyboard = { left: k.A.isDown || k.LEFT.isDown, right: k.D.isDown || k.RIGHT.isDown, jump: k.SPACE.isDown };
    // Polling tiap frame: jari yang digeser keluar tombol tidak membuat tombol "nyangkut".
    const touch = {};
    for (const p of this.scene.input.manager.pointers) {
      if (!p.isDown) continue;
      for (const b of BUTTONS) if (Math.hypot(p.x - b.x, p.y - b.y) <= RADIUS) touch[b.action] = true;
    }
    return this.merge(keyboard, touch);
  }
}
