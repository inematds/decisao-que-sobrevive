# 0005 Cache do catálogo por cinco minutos

- Status: aceita
- Data: 2027-05-20
- Responsável: Marina (líder técnica)
- Substitui: 0009

## Contexto
A página inicial lia o catálogo inteiro do banco a cada visita.

## Decisão
O catálogo fica em memória por cinco minutos antes de ser lido de novo.

## Alternativas consideradas
- Cache por uma hora: preço desatualizado por tempo demais.
- Sem cache e banco maior: custo fixo mais alto.

## Consequências
Melhora: a página inicial fica rápida. Piora: mudança de preço leva até cinco minutos para aparecer.
