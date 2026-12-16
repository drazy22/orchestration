-- Exemple : demandes internes. Chaque ligne appartient à un email (proprietaire).
CREATE TABLE IF NOT EXISTS demandes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  proprietaire TEXT NOT NULL,
  debut TEXT NOT NULL,
  fin TEXT NOT NULL,
  statut TEXT NOT NULL DEFAULT 'en_attente',
  cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_demandes_proprietaire ON demandes(proprietaire);
