# 0006 Provedor único de e-mail de pedido

- Status: aceita
- Data: 2026-08-01
- Responsável: Ana (produto)

## Contexto
Os e-mails de confirmação saíam do servidor da própria loja e caíam na caixa de spam.

## Decisão
Os e-mails de pedido saem por um provedor externo de e-mail.

## Alternativas consideradas
- Continuar no servidor próprio: continua caindo no spam.
- Dois provedores em paralelo: o dobro de contas e de custo.

## Consequências
Melhora: mais e-mails chegam. Piora: dependência de um fornecedor. Passa a valer: nenhum e-mail de pedido sai de outro lugar.
