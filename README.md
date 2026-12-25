# Decisão que Sobrevive: registre a decisão com o porquê, antes que alguém a desfaça

[![Decisão que Sobrevive](guia/assets/banner.jpg)](https://inematds.github.io/decisao-que-sobrevive/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/decisao-que-sobrevive/guia/**

## O que é

Pare de achar que escrever código é a parte difícil. A IA escreve código cada vez mais barato (isto é um argumento, não um número medido); o que continua caro é decidir bem e fazer a decisão sobreviver ao tempo. Isso começa registrando a decisão com o porquê. O kit cria registros de decisão (o que se chama de ADR, "architecture decision record"), confere se estão completos e gera um índice. Serve a quem decide ou ajuda a decidir como um sistema é feito, com IA no time. Roda no seu computador, sem IA e sem internet. Precisa de Python 3.9 ou mais novo (testado na 3.12).

**Os registros de exemplo são fictícios.** O kit confere a forma do registro, não se a decisão é boa.

## Começar pedindo à sua IA

```
Baixe https://github.com/inematds/decisao-que-sobrevive, rode os testes e a conferência de exemplo e mostre o resultado. Antes de instalar qualquer coisa, me diga o que vai instalar e espere o meu sim. Depois me ajude a registrar a minha primeira decisão real de arquitetura, com contexto, decisão, alternativas e consequências.
```

## As regras

| situação | problema | alerta |
|---|---|---|
| falta campo ou seção do registro | `campo_faltando` | sim |
| nenhuma alternativa registrada | `sem_alternativa` | sim |
| status fora de proposta, aceita, rejeitada, substituida, obsoleta | `status_invalido` | sim |
| diz "Substitui: NNNN" e o NNNN não existe | `substituicao_sem_origem` | sim |
| diz "Substitui: NNNN" e o NNNN não foi marcado como substituído | `substituicao_sem_marca` | sim |
| decisão aceita há mais de N dias sem revisão | `sem_revisao` | sim |
| mesmo número em dois arquivos | `numero_duplicado` | sim |

## Quanto custa

O guia e o kit são grátis, e o programa roda no seu computador sem IA e sem cobrança por uso. Se você preferir pedir à sua IA que instale e ajude a escrever, ela gasta o limite da assinatura que você já tem. Confira o preço do plano no site oficial.

- **🧠 IA:** Opcional: baixa o kit, roda o exemplo e ajuda a escrever a sua decisão. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Cria os registros, confere se estão completos e em dia e monta o índice. Roda em Python, sem gastar IA.

## O que vem no kit

Este kit serve para guardar cada decisão importante do seu sistema com o porquê e avisar, a cada conferência, quando um registro está incompleto ou velho demais. Para isso, você recebe:

**As peças principais**

- **[Criador de registros](adr.py)**: cria uma página numerada, com data e espaço para contexto, decisão, alternativas e consequências.
- **[Troca de decisão antiga](adr.py)**: marca a decisão antiga como substituída e liga uma à outra pelo número quando você registra a nova.
- **[Conferência dos registros](adr.py)**: aponta campo vazio, falta de alternativa, situação inválida, número repetido, troca mal marcada e falta de revisão.
- **[Aviso automático](adr.py)**: roda um comando seu para cada problema achado na conferência, como anotar numa lista.
- **[Índice das decisões](adr.py)**: monta uma tabela com número, título, situação e data de todas as decisões da pasta.
- **[Prazo de revisão](config.json)**: define quantos dias uma decisão aceita pode ficar sem revisão. Vem com 180, e você pode mudar.

**O que vem junto**

- **[Exemplo pronto](exemplo/decisoes)**: mostra seis registros inventados: um completo e cinco com defeitos de propósito, para ver a conferência agir.
- **[Playbook](PLAYBOOK.md)**: ensina a construir o kit do zero, passo a passo, com pedidos prontos para a sua IA e uma checagem em cada etapa.
- **[Regras por escrito](SPEC.md)**: descreve cada situação que a conferência aponta e serve de base para você mudar ou criar regras.
- **[Testes](tests/test_adr.py)**: confere com 17 testes automáticos se as regras e os comandos do programa funcionam como descrito.

## O processo, do início ao fim

1. ⚙️ Baixar: `git clone https://github.com/inematds/decisao-que-sobrevive && cd decisao-que-sobrevive`
2. ⚙️ Provar que funciona: `python3 -m unittest discover -s tests` (17 testes)
3. ⚙️ Rodar o exemplo: `python3 adr.py conferir exemplo/decisoes --config config.json --hoje 2027-06-01` (6 problemas em 6 registros; o `--hoje` fixa a data para o resultado não mudar)
4. 🧠 Registrar a sua primeira decisão: `python3 adr.py novo "Título da decisão" --pasta decisoes --responsavel "Seu nome"` e preencher o arquivo criado
5. 🧠 Mudou uma decisão antiga? `python3 adr.py novo "Novo título" --pasta decisoes --substitui 0001` (o 0001 passa a `substituida`)
6. ⚙️ Conferir: `python3 adr.py conferir decisoes --config config.json` (código de saída 1 se houver problema)
7. ⚙️ Receber o aviso: `... --ao-avisar 'echo "$CLASSE $ARQUIVO" >> avisos.txt'` (troque o `echo` por e-mail ou chat)
8. ⚙️ Gerar o índice: `python3 adr.py indice decisoes` (cria `decisoes/indice.md`)
9. ⚙️ Vários times: ponha a pasta `decisoes` no repositório comum e rode o passo 6 na integração contínua. Se der código 1, a mudança não entra.
10. 🧠 Revisar cada alerta: o kit aponta a forma, quem decide é você

## Limites

- Testado só com os registros de exemplo e casos escritos à mão (17 testes). Não foi testado em equipe real.
- Confere a forma do registro (campos, alternativas, substituição, data de revisão), não se a decisão é boa.
- Não lê o seu código nem sabe se a decisão foi seguida.
- Não substitui conversa nem governança: ajuda a não esquecer o porquê.

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md). Foco e fontes: [FOCO.md](FOCO.md). Regras: [SPEC.md](SPEC.md).
