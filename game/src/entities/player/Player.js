import { PLAYER } from '../../config/index.js';
import { createState, step } from './controller.js';
import { animate } from './animation.js';
export class Player {
  constructor(scene, x, y) {
    // Body fisika terpisah dari gambar, jadi ukuran sprite bisa diganti tanpa mengubah tabrakan.
    this.zone = scene.add.zone(x, y, PLAYER.body.w, PLAYER.body.h);
    scene.physics.add.existing(this.zone);
    this.body = this.zone.body;
    this.body.setGravityY(PLAYER.gravity).setMaxVelocityY(PLAYER.maxFall).setCollideWorldBounds(true);
    this.visual = scene.add.sprite(x, y, 'player').setOrigin(0.5, 176 / 192).setScale(0.75);
    this.state = createState();
  }
  update(input, dt) {
    const b = this.body;
    const s = step(this.state, input, { onFloor: b.blocked.down, vx: b.velocity.x, vy: b.velocity.y }, dt, PLAYER);
    b.setVelocity(s.vx, s.vy);
    animate(this.visual, s);
  }
  syncVisual() { this.visual.setPosition(this.zone.x, this.zone.y + PLAYER.body.h / 2); }
}
