export function setupCamera(scene, target, room) {
  scene.cameras.main.setBounds(0, 0, room.width, room.height).startFollow(target, true, 0.12, 0.12).setDeadzone(160, 120);
}
