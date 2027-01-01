// Gabungkan semua sumber (keyboard, sentuh, nanti gamepad). Aksi baru cukup ditambah di sini.
export const ACTIONS = ['left', 'right', 'jump'];
export function createActions() {
  let prev = {};
  return (...sources) => {
    const out = {};
    for (const a of ACTIONS) {
      const held = sources.some((s) => s[a]);
      out[a] = { held, pressed: held && !prev[a], released: !held && !!prev[a] };
      prev[a] = held;
    }
    return out;
  };
}
