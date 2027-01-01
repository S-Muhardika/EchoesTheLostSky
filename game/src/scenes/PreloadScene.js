import * as Phaser from 'phaser';
export class PreloadScene extends Phaser.Scene {
  constructor() { super('Preload'); }
  preload() {
    this.load.json('manifest', 'art/manifest.json');
    this.load.once('filecomplete-json-manifest', (_k, _t, m) => {
      this.load.spritesheet('player', `art/${m.player.file}`, { frameWidth: m.player.frame, frameHeight: m.player.frame });
      for (const k of m.images) this.load.image(k, `art/${k}.webp`);
    });
    this.load.on('loaderror', (f) => console.error('Aset gagal dimuat:', f.key));
  }
  create() {
    for (const [key, [start, end, frameRate, repeat]] of Object.entries(this.cache.json.get('manifest').player.anims))
      this.anims.create({ key, frames: this.anims.generateFrameNumbers('player', { start, end }), frameRate, repeat });
    this.scene.start('World');
  }
}
