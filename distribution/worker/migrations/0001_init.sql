CREATE TABLE IF NOT EXISTS inscrits (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT NOT NULL,
  formation TEXT NOT NULL,
  consentement_texte TEXT NOT NULL,
  inscrit_le TEXT NOT NULL DEFAULT (datetime('now')),
  derniere_visite TEXT NOT NULL DEFAULT (datetime('now')),
  telechargements INTEGER NOT NULL DEFAULT 0,
  UNIQUE (email, formation)
);
