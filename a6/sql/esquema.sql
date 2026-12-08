PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

CREATE TABLE kit (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE item (
    id INTEGER PRIMARY KEY,
    kit_id INTEGER NOT NULL,
    nome TEXT NOT NULL,
    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
    FOREIGN KEY (kit_id) REFERENCES kit(id)
);
