PRAGMA foreign_keys = ON;

-- Kit sem itens.
INSERT OR IGNORE INTO kit (id, nome) VALUES (3, 'Vazio');

-- LEFT JOIN inclui o kit mesmo quando nao existe item associado.
SELECT k.id AS kit_id,
       k.nome AS kit,
       i.id AS item_id,
       i.nome AS item,
       i.quantidade
FROM kit AS k
LEFT JOIN item AS i ON i.kit_id = k.id
ORDER BY k.id, i.id;
