PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;

-- Contagem antes.
SELECT COUNT(*) AS antes
FROM item
WHERE kit_id = 99;

-- Tentativa de item em kit inexistente.
INSERT INTO item (id, kit_id, nome, quantidade)
VALUES (99, 99, 'Item invalido', 1);

-- Contagem depois.
SELECT COUNT(*) AS depois
FROM item
WHERE kit_id = 99;
