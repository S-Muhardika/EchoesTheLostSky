import * as Phaser from 'phaser';
import { BUTTONS } from '../input/InputSystem.js';
export class HudScene extends Phaser.Scene {
  constructor() { super('Hud'); }
  create() {
    for (const b of BUTTONS) this.add.image(b.x, b.y, `btn_${b.action}`).setAlpha(0.65);
  }
}
