# Decisions That Survive: record the decision and why you made it before someone reverses it

[![Decisions That Survive](guia/assets/banner-en.jpg)](https://inematds.github.io/decisao-que-sobrevive/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## 📖 User guide

Full guide (landing page + walkthrough): **https://inematds.github.io/decisao-que-sobrevive/guia/en/**

## What it is

Stop assuming that writing code is the hard part. AI is making code cheaper to write (this is an argument, not a measured figure); what's still costly is making good decisions and making them last. Start by recording what you decided and why. The kit creates architecture decision records (ADRs), checks them for completeness, and generates an index. It's for anyone who decides or helps decide how to build a system with AI on the team. It runs on your computer without AI or an internet connection. It requires Python 3.9 or later (tested on 3.12).

**The example records are fictional.** The kit checks the structure of the record. Judging the quality of the decision is up to you.

## Start by asking your AI

```
Download https://github.com/inematds/decisao-que-sobrevive, run the tests and the example check, and show me the results. Before installing anything, tell me what you plan to install and wait for my approval. Then help me record my first real architecture decision, including the context, decision, alternatives, and consequences.
```

## The rules

| situation | issue | alert |
|---|---|---|
| a field or section is missing from the record | `campo_faltando` | yes |
| no alternatives are recorded | `sem_alternativa` | yes |
| status is outside the allowed set of proposta, aceita, rejeitada, substituida, obsoleta | `status_invalido` | yes |
| the record says "Substitui: NNNN" and NNNN does not exist | `substituicao_sem_origem` | yes |
| the record says "Substitui: NNNN" and NNNN has not been marked as superseded | `substituicao_sem_marca` | yes |
| the decision was accepted more than N days ago and has not been reviewed | `sem_revisao` | yes |
| the same number appears in two files | `numero_duplicado` | yes |

## How much it costs

The guide and the kit are free, and the program runs on your computer without AI and with no usage fees. If you'd rather ask your AI to install it and help you write, it uses the limit of the subscription you already have. Check the plan's price on the official website.

- **🧠 AI:** Optional: downloads the kit, runs the example, and helps you write your decision. Uses your plan's limit.
- **⚙️ Software, no AI:** Creates the records, checks that they're complete and up to date, and builds the index. Runs in Python, without using AI.

## What’s in the kit

This kit helps you record every important decision about your system and why you made it. Every time you run the check, it alerts you if a record is incomplete or too old. Here’s what you get:

**The main pieces**

- **[Decision record creator](adr.py)**: creates a numbered, dated page with space for the context, decision, alternatives, and consequences.
- **[Replacing a decision](adr.py)**: marks the old decision as replaced and links the two records by number when you record the new decision.
- **[Decision record check](adr.py)**: flags blank fields, missing alternatives, invalid statuses, duplicate numbers, incorrectly marked replacements, and overdue reviews.
- **[Automatic alerts](adr.py)**: runs a command you choose for each problem the check finds, such as adding it to a list.
- **[Decision index](adr.py)**: builds a table of every decision in the folder with its number, title, status, and date.
- **[Review deadline](config.json)**: sets how many days an accepted decision can go without review. The default is 180 days, and you can change it.

**What’s included**

- **[Example records](exemplo/decisoes)**: shows six made-up records, one complete and five with deliberate problems, so you can see what the check flags.
- **[Playbook (in Portuguese)](PLAYBOOK.md)**: walks you through building the kit from scratch, with ready-to-use prompts for your AI and a check at each step.
- **[Written rules (in Portuguese)](SPEC.md)**: describes each problem the check flags and gives you a starting point for changing or adding rules.
- **[Tests](tests/test_adr.py)**: uses 17 automated tests to verify that the rules and the program’s commands work as described.

## The process from start to finish

1. ⚙️ Download the kit: `git clone https://github.com/inematds/decisao-que-sobrevive && cd decisao-que-sobrevive`
2. ⚙️ Verify that it works: `python3 -m unittest discover -s tests` (17 tests)
3. ⚙️ Run the example: `python3 adr.py conferir exemplo/decisoes --config config.json --hoje 2027-06-01` (6 issues across 6 records. The `--hoje` option fixes the date so the result stays the same.)
4. 🧠 Record your first decision: `python3 adr.py novo "Título da decisão" --pasta decisoes --responsavel "Seu nome"` and fill in the generated file
5. 🧠 Changed an earlier decision? `python3 adr.py novo "Novo título" --pasta decisoes --substitui 0001` (0001 is marked `substituida`)
6. ⚙️ Check the records: `python3 adr.py conferir decisoes --config config.json` (exit code 1 if any issues are found)
7. ⚙️ Receive alerts: `... --ao-avisar 'echo "$CLASSE $ARQUIVO" >> avisos.txt'` (replace `echo` with a command that sends an email or chat message)
8. ⚙️ Generate the index: `python3 adr.py indice decisoes` (creates `decisoes/indice.md`)
9. ⚙️ For multiple teams, put the `decisoes` folder in the shared repository and run step 6 in continuous integration. Block the change if the command returns exit code 1.
10. 🧠 Review each alert. The kit flags issues with the record's structure, and you decide how to address them.

## Limitations

- Tested only with the example records and hand-written cases (17 tests). It has yet to be tested with a real team.
- Checks the structure of the record (fields, alternatives, supersession, and review date). Evaluating the decision requires human judgment.
- Checking whether the code follows the decision is outside the scope of the kit.
- Keeping the reasoning on record supports team discussions and governance.

Build it from scratch with [PLAYBOOK.md](PLAYBOOK.md). See the focus and sources in [FOCO.md](FOCO.md) and the rules in [SPEC.md](SPEC.md).