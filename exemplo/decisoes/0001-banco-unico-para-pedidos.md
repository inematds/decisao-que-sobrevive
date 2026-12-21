# 0001 Um banco único para pedidos e estoque

- Status: aceita
- Data: 2027-02-01
- Responsável: Marina (líder técnica)
- Revisada em: 2027-05-10

## Contexto
A loja fictícia Cantinho vende cerca de 200 pedidos por dia. Pedidos e estoque ficavam em dois sistemas e a contagem de estoque divergia toda semana.

## Decisão
Pedidos e estoque passam a morar no mesmo banco relacional, na mesma transação.

## Alternativas consideradas
- Dois bancos com sincronização noturna: mantém a divergência de até um dia.
- Um serviço de estoque separado: complexo demais para o tamanho do time hoje.

## Consequências
Melhora: o estoque nunca vende o que não tem. Piora: um problema no banco para as duas funções. Passa a valer: toda tabela nova de pedido ou estoque entra neste banco. Revisar quando passar de 5 mil pedidos por dia.
