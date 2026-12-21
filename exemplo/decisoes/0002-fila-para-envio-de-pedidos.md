# 0002 Fila de mensagens para avisar o envio

- Status: aceita
- Data: 2027-01-20
- Responsável: Caio (dev)
- Revisada em: 2027-05-01

## Contexto
Avisar o transportador na hora do pedido deixava o site lento quando o transportador demorava.

## Decisão
Os avisos de envio vão para uma fila e um processo separado entrega ao transportador.

## Alternativas consideradas
Nenhuma.

## Consequências
Melhora: o site não espera o transportador. Piora: o aviso pode chegar com atraso de alguns minutos.
