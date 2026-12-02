# Modelo em objetos

## ItemKit
- Atributos: nome, _quantidade
- Métodos: quantidade, retirar, __repr__
- Invariantes: nome não vazio; quantidade inteira positiva.

## Kit
- Atributos: nome, _itens
- Métodos: itens, adicionar, total
- Invariantes: cada kit possui sua própria lista; cada item é um ItemKit.

## Relação
Um Kit contém de zero a muitos ItemKit.
