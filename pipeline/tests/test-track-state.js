// test-track-state.js — Tests de resumibilidad/idempotencia de track-state.js (ROADMAP §2.0)
// Ejecutar con: NODE_PATH=<node_modules> node --test pipeline/tests/
// better-sqlite3 no está en el repo: los workflows lo instalan; local, cualquiera de
//   NODE_PATH=/tmp/tsenv/node_modules node --test pipeline/tests/

const { test } = require("node:test");
const assert = require("node:assert/strict");
const os = require("node:os");
const path = require("node:path");
const fs = require("node:fs");

const ts = require("../shared/track-state.js");

const ALBUM = {
  micro: "worship",
  album_id: "album-001",
  language: "es",
  version: "v1",
  tracks: ["track-01", "track-02", "track-03"],
};

function freshDb(tmpdir) {
  const dir = fs.mkdtempSync(path.join(tmpdir ?? os.tmpdir(), "ts-"));
  return { dir, db: ts.open(path.join(dir, "state.db")) };
}

const wid = (t) => `worship:album-001:${t}:es:v1`;

test("open crea esquema e índice (WAL)", () => {
  const { db, dir } = freshDb();
  const tables = db.prepare("SELECT name FROM sqlite_master WHERE type='table'").all().map((r) => r.name);
  assert.ok(tables.includes("track_state"));
  assert.equal(db.pragma("journal_mode", { simple: true }), "wal");
  fs.rmSync(dir, { recursive: true, force: true });
});

test("ensureAlbum inserta pending y es idempotente", () => {
  const { db, dir } = freshDb();
  assert.equal(ts.ensureAlbum(db, ALBUM), 3);
  assert.equal(ts.ensureAlbum(db, ALBUM), 0); // segunda llamada: 0 insertados
  const rows = ts.pendingTracks(db, ALBUM);
  assert.equal(rows.length, 3);
  assert.ok(rows.every((r) => r.status === "pending" && r.attempts === 0));
  assert.deepEqual(rows.map((r) => r.watermark_id), [wid("track-01"), wid("track-02"), wid("track-03")]);
  fs.rmSync(dir, { recursive: true, force: true });
});

test("markStatus done + pendingTracks filtra los completados", () => {
  const { db, dir } = freshDb();
  ts.ensureAlbum(db, ALBUM);
  ts.markStatus(db, wid("track-01"), "done");
  ts.markStatus(db, wid("track-02"), "done");
  const remaining = ts.pendingTracks(db, ALBUM);
  assert.deepEqual(remaining.map((r) => r.watermark_id), [wid("track-03")]);
  const t1 = ts.getTrack(db, wid("track-01"));
  assert.equal(t1.status, "done");
  assert.equal(t1.attempts, 1);
  fs.rmSync(dir, { recursive: true, force: true });
});

test("resumibilidad: workflow interrumpido reintenta SOLO los no-done", () => {
  const { db, dir } = freshDb();
  ts.ensureAlbum(db, ALBUM);
  ts.markStatus(db, wid("track-01"), "done");
  // run 2 se corta durante track-02:
  ts.markStatus(db, wid("track-02"), "failed");
  // run 3: asegura álbum (idempotente) y procesa pendientes → solo track-02 (failed) y track-03
  ts.ensureAlbum(db, ALBUM);
  const pending = ts.pendingTracks(db, ALBUM).map((r) => r.watermark_id);
  assert.deepEqual(pending, [wid("track-02"), wid("track-03")]); // track-01 done NO se reprocesa
  ts.markStatus(db, wid("track-02"), "done");
  ts.markStatus(db, wid("track-03"), "done");
  assert.equal(ts.albumComplete(db, ALBUM), true);
  assert.equal(ts.getTrack(db, wid("track-02")).attempts, 2); // intento del run 2 + run 3
  fs.rmSync(dir, { recursive: true, force: true });
});

test("albumComplete false con pendientes, true sin ellos", () => {
  const { db, dir } = freshDb();
  ts.ensureAlbum(db, ALBUM);
  assert.equal(ts.albumComplete(db, ALBUM), false);
  for (const t of ALBUM.tracks) ts.markStatus(db, wid(t), "done");
  assert.equal(ts.albumComplete(db, ALBUM), true);
  fs.rmSync(dir, { recursive: true, force: true });
});

test("markStatus desconocido lanza; status inválido lanza", () => {
  const { db, dir } = freshDb();
  ts.ensureAlbum(db, ALBUM);
  assert.throws(() => ts.markStatus(db, "worship:x:y:z:w", "done"), /desconocido/);
  assert.throws(() => ts.markStatus(db, wid("track-01"), "published"));
  assert.throws(() => ts.ensureAlbum(db, { ...ALBUM, tracks: "no-array" }));
  assert.throws(() => ts.ensureAlbum(db, { ...ALBUM, language: "" }));
  fs.rmSync(dir, { recursive: true, force: true });
});

test("álbumes independientes: otros álbumes no se afectan", () => {
  const { db, dir } = freshDb();
  ts.ensureAlbum(db, ALBUM);
  const other = { ...ALBUM, version: "v2", tracks: ["track-01"] };
  ts.ensureAlbum(db, other);
  ts.markStatus(db, "worship:album-001:track-01:es:v2", "done"); // el de v2, no el de v1
  assert.equal(ts.albumComplete(db, other), true);
  assert.equal(ts.albumComplete(db, ALBUM), false); // v1 sigue pendiente
  assert.equal(ts.resetAlbum(db, ALBUM), 3);
  assert.equal(ts.pendingTracks(db, ALBUM).length, 0); // eliminado
  assert.equal(ts.getTrack(db, wid("track-01")), null);
  fs.rmSync(dir, { recursive: true, force: true });
});
