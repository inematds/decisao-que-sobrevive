# 0003 Login por token de vida curta

- Status: aprovada
- Data: 2027-03-03

## Contexto
O login antigo guardava a sessão por semanas.

## Decisão
O token de acesso dura 15 minutos e é renovado em segundo plano.

## Alternativas consideradas
- Sessão longa em cookie: o risco de roubo dura semanas.
- Login a cada visita: irrita o cliente.

## Consequências
Melhora: sessão roubada vale pouco. Piora: mais chamadas ao servidor de login.
