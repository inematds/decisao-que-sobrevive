# SPEC: decisao-que-sobrevive (desenvolvimento guiado por especificação)

Cada linha abaixo vira um teste em `tests/test_adr.py`. Mudou a regra? Mude aqui primeiro, depois o teste, depois o código.

Entrada: uma pasta com arquivos `NNNN-titulo.md`. Cada um tem os campos `Status`, `Data` e `Responsável` e as seções `Contexto`, `Decisão`, `Alternativas consideradas` e `Consequências`. Campos opcionais: `Substitui`, `Substituída por`, `Revisada em`.

Status válidos: `proposta`, `aceita`, `rejeitada`, `substituida`, `obsoleta`.

| # | Situação | Problema | Alerta |
|---|---|---|---|
| 1 | registro completo e em dia | (nada) | não |
| 2 | falta um campo ou uma seção, ela está vazia ou ainda tem o texto do modelo | `campo_faltando` | sim |
| 3 | a seção de alternativas está vazia ou diz "nenhuma" | `sem_alternativa` | sim |
| 4 | status fora da lista | `status_invalido` | sim |
| 5 | diz `Substitui: NNNN` e o NNNN não existe | `substituicao_sem_origem` | sim |
| 6 | diz `Substitui: NNNN`, o NNNN existe e não está com status `substituida` | `substituicao_sem_marca` | sim |
| 7 | status `aceita` há mais de `revisar_apos_dias` dias (conta da data ou de `Revisada em`, a mais recente) | `sem_revisao` | sim |
| 8 | o mesmo número em dois arquivos | `numero_duplicado` | sim |

Comandos:
- `novo "título"`: cria o próximo número a partir do modelo (`--substitui NNNN` marca o antigo como substituído).
- `conferir pasta`: lista os problemas, código de saída 1 se houver algum. `--ao-avisar "cmd"` roda o comando uma vez por problema, com `$ARQUIVO`, `$CLASSE` e `$NUMERO`.
- `indice pasta`: gera `indice.md` com número, título, status e data.

Fora da spec: julgar se a decisão é boa, ler código, ligar com ferramentas de terceiros.
