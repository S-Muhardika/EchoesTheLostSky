// PLACEHOLDER: semua tekstur di sini dicatat di docs/ASSET_GAP_REPORT.md
export function makePlaceholders(scene) {
  const g = scene.add.graphics();
  const make = (key, w, h, draw) => { g.clear(); draw(); g.generateTexture(key, w, h); };
  make('ph_player', 40, 86, () => { g.fillStyle(0x83e2d7).fillRoundedRect(0, 0, 40, 86, 16); g.fillStyle(0x24364b).fillCircle(29, 22, 5); });
  make('ph_far', 512, 720, () => { g.fillStyle(0x3b526b).fillEllipse(140, 260, 220, 60).fillEllipse(400, 170, 140, 40); });
  make('ph_mid', 512, 720, () => { g.fillStyle(0x4d6a80).fillTriangle(40, 720, 220, 380, 400, 720).fillTriangle(300, 720, 420, 470, 512, 720); });
  g.destroy();
}
