PRAGMA foreign_keys = ON;

-- 1. Listagem filtrada e ordenada.
SELECT id, kit_id, nome, quantidade
FROM item
WHERE quantidade >= 2
ORDER BY quantidade DESC, id;

-- 2. Item com o nome do kit.
SELECT i.id, i.nome AS item, i.quantidade, k.nome AS kit
FROM item AS i
JOIN kit AS k ON k.id = i.kit_id
ORDER BY i.id;

-- 3. Alterar apenas o Cabo do segundo kit.
SELECT id, kit_id, nome, quantidade
FROM item
WHERE id = 2;

UPDATE item
SET quantidade = 4
WHERE id = 2;

SELECT id, kit_id, nome, quantidade
FROM item
WHERE id = 2;

-- 4. Remover o Notebook do primeiro kit.
SELECT id, kit_id, nome, quantidade
FROM item
WHERE id = 3;

DELETE FROM item
WHERE id = 3;

SELECT id, kit_id, nome, quantidade
FROM item
WHERE id = 3;

-- Confirmacao: os dois Cabos permanecem separados.
SELECT id, kit_id, nome, quantidade
FROM item
WHERE nome = 'Cabo'
ORDER BY id;
