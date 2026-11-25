// track-state.js — Estado por track en SQLite (ROADMAP §2.0): resumibilidad e idempotencia.
// Un workflow interrumpido a mitad de álbum se reintenta y SOLO procesa los tracks faltantes.
// Alcance: album = micro + album_id + language + version (coincide con watermark_id).

"use strict";

const path = require("node:path");
const fs = require("node:fs");

let Database = null;

/**
 * Abre (o crea) la base de estados en dbPath. Tabla:
 *   track_state(watermark_id TEXT PRIMARY KEY, micro, album_id, track_id, language, version,
 *               status CHECK IN ('pending','done','failed'), attempts, updated_at)
 * WAL + synchronous FULL: el runner puede morir en cualquier momento (timeout) y el
 * reintento debe leer estado consistente ("done" escrito DE VERDAD significa publicado).
 */
function open(dbPath) {
  if (!Database) {
    let mod;
    try {
      mod = require("better-sqlite3");
    } catch {
      throw new Error("track-state: falta dependencia 'better-sqlite3' (npm install)");
    }
    // Soporta export default (ESM interop) y module.exports (CJS)
    Database = mod.Database || mod.default || mod;
    if (typeof Database !== "function") {
      throw new Error("track-state: export inesperado de better-sqlite3");
    }
  }
  fs.mkdirSync(path.dirname(dbPath), { recursive: true });
  const db = new Database(dbPath);
  db.pragma("journal_mode = WAL");
  db.pragma("synchronous = FULL");
  db.exec(`
    CREATE TABLE IF NOT EXISTS track_state (
      watermark_id TEXT PRIMARY KEY,
      micro        TEXT NOT NULL,
      album_id     TEXT NOT NULL,
      track_id     TEXT NOT NULL,
      language     TEXT NOT NULL,
      version      TEXT NOT NULL,
      status       TEXT NOT NULL CHECK (status IN ('pending','done','failed')),
      attempts     INTEGER NOT NULL DEFAULT 0,
      updated_at   TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_track_state_album
      ON track_state (micro, album_id, language, version, status);
  `);
  return db;
}

const VALID_STATUS = new Set(["pending", "done", "failed"]);

function validateTrack(track) {
  for (const key of ["micro", "album_id", "track_id", "language", "version"]) {
    const value = track[key];
    if (typeof value !== "string" || !/^[^:\s]+$/.test(value)) {
      throw new TypeError(`track.${key} inválido: ${JSON.stringify(value)}`);
    }
  }
}

function normalize(row) {
  if (!row) return null;
  return {
    watermark_id: row.watermark_id,
    micro: row.micro,
    album_id: row.album_id,
    track_id: row.track_id,
    language: row.language,
    version: row.version,
    status: row.status,
    attempts: Number(row.attempts),
    updated_at: row.updated_at,
  };
}

const SELECT =
  "SELECT watermark_id, micro, album_id, track_id, language, version, status, attempts, updated_at FROM track_state";

/**
 * Garantiza las filas de todos los tracks del álbum con status 'pending' (idempotente:
 * no toca los que ya existen). Devuelve el nº de filas insertadas.
 */
function ensureAlbum(db, album) {
  for (const key of ["micro", "album_id", "language", "version"]) {
    if (typeof album[key] !== "string" || !album[key]) {
      throw new TypeError(`album.${key} es obligatorio`);
    }
  }
  if (!Array.isArray(album.tracks)) throw new TypeError("album.tracks debe ser un array");

  const insert = db.prepare(
    `INSERT OR IGNORE INTO track_state (watermark_id, micro, album_id, track_id, language, version, status, attempts, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, 'pending', 0, ?)`,
  );
  const now = () => new Date().toISOString();
  let inserted = 0;
  const tx = db.transaction(() => {
    for (const trackId of album.tracks) {
      validateTrack({ micro: album.micro, album_id: album.album_id, track_id: String(trackId), language: album.language, version: album.version });
      const watermark_id = `${album.micro}:${album.album_id}:${String(trackId)}:${album.language}:${album.version}`;
      inserted += insert.run(watermark_id, album.micro, album.album_id, String(trackId), album.language, album.version, now()).changes;
    }
  });
  tx();
  return inserted;
}

/**
 * Marca un track con status + intentos incrementados. Falla (throw) si el track no
 * existe — el orquestador debe llamar ensureAlbum antes de procesar.
 */
function markStatus(db, watermarkId, status) {
  if (!VALID_STATUS.has(status)) throw new TypeError(`status inválido: ${status}`);
  const result = db
    .prepare("UPDATE track_state SET status = ?, attempts = attempts + 1, updated_at = ? WHERE watermark_id = ?")
    .run(status, new Date().toISOString(), watermarkId);
  if (result.changes === 0) {
    throw new Error(`track desconocido: ${watermarkId} (¿ensureAlbum previo?)`);
  }
  return { watermark_id: watermarkId, status };
}

/** Tracks pendientes del álbum. Reintenta también los 'failed' (status != 'done'). */
function pendingTracks(db, album) {
  const rows = db
    .prepare(`${SELECT} WHERE micro = ? AND album_id = ? AND language = ? AND version = ? AND status != 'done'`)
    .all(album.micro, album.album_id, album.language, album.version);
  return rows.map(normalize);
}

function getTrack(db, watermarkId) {
  return normalize(db.prepare(`${SELECT} WHERE watermark_id = ?`).get(watermarkId));
}

/** El álbum está completo cuando no queda ningún track sin 'done'. */
function albumComplete(db, album) {
  const row = db
    .prepare(`SELECT COUNT(*) AS n FROM track_state
              WHERE micro = ? AND album_id = ? AND language = ? AND version = ? AND status != 'done'`)
    .get(album.micro, album.album_id, album.language, album.version);
  return row.n === 0;
}

/** Limpieza: borra TODO el estado de un álbum (sin tocar otros álbumes). */
function resetAlbum(db, album) {
  const info = db
    .prepare("DELETE FROM track_state WHERE micro = ? AND album_id = ? AND language = ? AND version = ?")
    .run(album.micro, album.album_id, album.language, album.version);
  return info.changes;
}

module.exports = { open, ensureAlbum, markStatus, pendingTracks, getTrack, albumComplete, resetAlbum, VALID_STATUS };
