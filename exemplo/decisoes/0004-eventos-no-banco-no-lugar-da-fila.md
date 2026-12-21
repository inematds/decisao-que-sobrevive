# 0004 Eventos gravados no banco no lugar da fila

- Status: aceita
- Data: 2027-05-15
- Responsável: Caio (dev)
- Substitui: 0002

## Contexto
A fila de mensagens exigiu mais um serviço para cuidar e caiu duas vezes no mês.

## Decisão
Os avisos de envio saem de uma tabela de eventos no próprio banco, lida por um processo agendado.

## Alternativas consideradas
- Manter a fila e contratar um serviço gerenciado: custo mensal novo.
- Voltar a avisar na hora do pedido: deixa o site lento de novo.

## Consequências
Melhora: um serviço a menos para cuidar. Piora: o aviso tem atraso de até um minuto.
