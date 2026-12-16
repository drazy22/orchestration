-- L'agent prépare (statut a_valider), l'humain valide (statut valide).
CREATE TABLE IF NOT EXISTS brouillons (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  proprietaire TEXT NOT NULL,
  avis TEXT NOT NULL,
  reponse TEXT NOT NULL,
  statut TEXT NOT NULL DEFAULT 'a_valider',
  cree_le TEXT NOT NULL DEFAULT (datetime('now')),
  valide_le TEXT
);
CREATE INDEX IF NOT EXISTS idx_brouillons_proprietaire ON brouillons(proprietaire);
