-- Schéma initial : comptes. Chaque donnée utilisateur porte proprietaire.
CREATE TABLE IF NOT EXISTS comptes (
  id TEXT PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  cree_le TEXT NOT NULL DEFAULT (datetime('now'))
);
