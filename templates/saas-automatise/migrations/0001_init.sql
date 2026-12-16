CREATE TABLE IF NOT EXISTS comptes (
  id TEXT PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS taches_planifiees (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tache TEXT NOT NULL,
  passe_le TEXT NOT NULL DEFAULT (datetime('now')),
  resultat TEXT
);
