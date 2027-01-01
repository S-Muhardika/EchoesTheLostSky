import * as Phaser from 'phaser';
import room from '../data/testRoom.js';
import { Player } from '../entities/player/Player.js';
import { InputSystem } from '../input/InputSystem.js';
import { createParallax } from '../systems/parallax.js';
import { setupCamera } from '../systems/camera.js';
export class WorldScene extends Phaser.Scene {
  constructor() { super('World'); }
  create() {
    this.scrollLayers = createParallax(this);
    this.physics.world.setBounds(0, 0, room.width, room.height + 200);
    const solids = room.platforms.map(([x, y, w, h]) => {
      // Gambar sama persis dengan kotak tabrakan.
      const r = this.add.tileSprite(x + w / 2, y + h / 2, w, h, h > 40 ? 'ground' : 'ledge');
      this.physics.add.existing(r, true);
      return r;
    });
    this.player = new Player(this, room.spawn.x, room.spawn.y);
    this.physics.add.collider(this.player.zone, solids);
    this.controls = new InputSystem(this);
    setupCamera(this, this.player.zone, room);
    this.events.on('postupdate', () => { this.player.syncVisual(); this.scrollLayers(); });
    this.scene.launch('Hud');
  }
  update(_t, dt) {
    this.player.update(this.controls.read(), Math.min(dt, 50));
    if (this.player.zone.y > room.height + 80) this.player.body.reset(room.spawn.x, room.spawn.y);
  }
}
