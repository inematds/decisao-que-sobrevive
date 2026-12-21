# Playbook: construir o Decisão que Sobrevive do zero

## O que você vai construir

Um programa de uma página que cria registros de decisão numerados, confere se estão completos e em dia e gera um índice. Roda no seu computador, sem IA e sem internet. Os registros de exemplo são inventados.

```
decisoes/NNNN-titulo.md ──> adr.py conferir ──> problemas na tela (código 1 se houver)
        ▲                          └─> --ao-avisar "seu comando", um por problema
        └── adr.py novo            adr.py indice ──> decisoes/indice.md
```

## Antes de começar

- Python 3.9 ou mais novo e Git. Nenhum pacote extra. Custo: zero.
- Testado em Linux, com Python 3.12, em 21/12/2026. Windows e Mac não foram testados.

## A árvore final

```
decisao-que-sobrevive/
├── SPEC.md                 a especificação: cada linha vira um teste
├── adr.py                  o programa: novo, conferir, indice
├── config.json             quantos dias até pedir revisão
├── exemplo/decisoes/       seis registros inventados (um completo, cinco com defeito de propósito)
├── tests/test_adr.py       17 testes
└── README.md, FOCO.md, LICENSE, guia/
```

## Passos

1. 🧠 **Crie a pasta e o Git.** `mkdir decisao-que-sobrevive && cd decisao-que-sobrevive && git init -b main`. Conferência: `git status` diz "No commits yet".
2. 🧠 **Escreva a especificação primeiro.** Crie `SPEC.md` com uma tabela: situação, problema, alerta. As oito linhas do repositório são o modelo. Conferência: cada linha descreve uma situação em uma frase.
3. 🤖 **Peça os registros de exemplo.** Prompt para o Claude Code ou o Codex: `Crie exemplo/decisoes com seis registros NNNN-titulo.md de uma loja fictícia, com os campos Status, Data, Responsável e as seções Contexto, Decisão, Alternativas consideradas, Consequências. Um completo; os outros com um defeito cada, de forma que as regras da SPEC.md disparem (sem alternativa, status inválido e responsável faltando, substituição sem marca, substituição sem origem, aceita há muito tempo sem revisão).` Conferência: `ls exemplo/decisoes | wc -l` → 6.
4. 🤖 **Peça os testes antes do código.** Prompt: `Leia a SPEC.md e escreva tests/test_adr.py com unittest: um teste por linha da tabela, mais um que roda o exemplo inteiro.` Conferência: `python3 -m unittest discover -s tests` falha, porque o `adr.py` ainda não existe. É esperado.
5. 🤖 **Peça o programa.** Prompt: `Escreva adr.py só com a biblioteca padrão, com os subcomandos novo, conferir e indice, como diz a SPEC.md. Código de saída 1 se houver problema; --ao-avisar roda um comando por problema com $ARQUIVO, $CLASSE e $NUMERO; --hoje fixa a data.` O arquivo pronto está em `adr.py` neste repositório. Conferência: `python3 -m unittest discover -s tests` → `Ran 17 tests ... OK`.
6. 🧠 **Crie o config.json.** Um número: `revisar_apos_dias` (180). Conferência: `python3 adr.py conferir exemplo/decisoes --config config.json --hoje 2027-06-01` → `6 problema(s) em 6 registro(s)`.
7. 🧠 **Registre uma decisão sua.** `python3 adr.py novo "Usar um banco só" --pasta decisoes --responsavel "Seu nome"`, abra o arquivo e preencha. Conferência: `python3 adr.py conferir decisoes` → aponta que as seções ainda têm o texto do modelo; preenchido, `0 problema(s)`.
8. ⚙️ **Ligue o aviso.** `python3 adr.py conferir decisoes --ao-avisar 'echo "$CLASSE $ARQUIVO" >> avisos.txt'`. Conferência: `cat avisos.txt` mostra uma linha por problema.
9. ⚙️ **Gere o índice.** `python3 adr.py indice decisoes`. Conferência: `head decisoes/indice.md` mostra a tabela.

## Agendamento (opcional)

Para conferir toda segunda de manhã, no Linux: `crontab -e` e a linha `0 8 * * 1 cd ~/decisao-que-sobrevive && python3 adr.py conferir decisoes --config config.json --ao-avisar 'seu-comando'`. Veja se rodou pelo seu comando de aviso. Para parar, apague a linha. Em equipe, rode a mesma conferência na integração contínua do repositório.

## Quando der errado

- `falta o campo Responsável`: a linha precisa ser `- Responsável: Nome`, com hífen e dois-pontos, antes da primeira seção `##`.
- Nada é encontrado: o arquivo precisa começar com o número e um hífen (`0007-titulo.md`) e terminar em `.md`.
- `sem_revisao` em tudo: a data de hoje passou do limite. Revise a decisão e escreva `- Revisada em: AAAA-MM-DD`, ou aumente `revisar_apos_dias`.

## Próximos passos

- Mude uma regra: edite a `SPEC.md`, depois o teste, depois o `adr.py`.
- Nova regra, por exemplo "decisão sem responsável aceita": uma linha na especificação, um teste e poucas linhas no código.
- Dados de decisões reais podem ter segredo: revise antes de publicar.
