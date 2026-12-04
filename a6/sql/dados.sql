PRAGMA foreign_keys = ON;

-- Dois kits ficticios.
INSERT INTO kit (id, nome) VALUES (1, 'Redes');
INSERT INTO kit (id, nome) VALUES (2, 'Suporte');

-- Tres itens: um Cabo em cada kit.
INSERT INTO item (id, kit_id, nome, quantidade)
VALUES (1, 1, 'Cabo', 3);

INSERT INTO item (id, kit_id, nome, quantidade)
VALUES (2, 2, 'Cabo', 5);

INSERT INTO item (id, kit_id, nome, quantidade)
VALUES (3, 1, 'Notebook', 2);
