#!/usr/bin/env python3
"""adr.py: cria, confere e indexa registros de decisão (ADR). Só biblioteca padrão, sem IA, sem internet."""
import argparse, json, os, re, subprocess, sys, unicodedata
from datetime import date, datetime

STATUS = ["proposta", "aceita", "rejeitada", "substituida", "obsoleta"]
CAMPOS = ["Status", "Data", "Responsável"]
SECOES = ["Contexto", "Decisão", "Alternativas consideradas", "Consequências"]
VAZIO = {"", "-", "nenhuma", "nenhum", "n/a", "na", "nao ha", "não há", "todo", "preencher"}
MARCAS_MODELO = ["Qual problema ou pressão levou a esta decisão?", "O que ficou decidido, em uma ou duas frases.",
                 "por que não foi escolhida.", "O que melhora, o que piora e o que passa a ser obrigatório"]
PADRAO_CFG = {"revisar_apos_dias": 180}

MODELO = """# {num} {titulo}

- Status: proposta
- Data: {data}
- Responsável: {resp}
{extra}
## Contexto
Qual problema ou pressão levou a esta decisão? Escreva o que quem chegar daqui a um ano precisa saber.

## Decisão
O que ficou decidido, em uma ou duas frases.

## Alternativas consideradas
- Alternativa A: por que não foi escolhida.
- Alternativa B: por que não foi escolhida.

## Consequências
O que melhora, o que piora e o que passa a ser obrigatório por causa desta decisão.
"""


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip()


def slug(t):
    s = re.sub(r"[^a-z0-9]+", "-", norm(t)).strip("-")
    return s[:50] or "decisao"


def ler_registro(caminho):
    """Lê um registro. Devolve dict com numero, titulo, campos (chaves normalizadas) e secoes."""
    texto = open(caminho, encoding="utf-8").read()
    nome = os.path.basename(caminho)
    r = {"arquivo": nome, "numero": None, "titulo": "", "campos": {}, "secoes": {}}
    m = re.match(r"(\d+)-", nome)
    if m:
        r["numero"] = m.group(1)
    secao = None
    for linha in texto.splitlines():
        if linha.startswith("# ") and not r["titulo"]:
            r["titulo"] = linha[2:].strip()
            m2 = re.match(r"(\d+)\s+(.*)", r["titulo"])
            if m2:
                r["titulo"] = m2.group(2)
            continue
        m3 = re.match(r"##\s+(.*)", linha)
        if m3:
            secao = norm(m3.group(1))
            r["secoes"][secao] = ""
            continue
        if secao is None:
            m4 = re.match(r"-\s*([^:]+):\s*(.*)", linha)
            if m4:
                r["campos"][norm(m4.group(1))] = m4.group(2).strip()
        else:
            r["secoes"][secao] += linha + "\n"
    return r


def ler_pasta(pasta):
    return [ler_registro(os.path.join(pasta, f)) for f in sorted(os.listdir(pasta))
            if f.endswith(".md") and re.match(r"\d+-", f)]


def data_de(txt):
    try:
        return date.fromisoformat((txt or "").strip()[:10])
    except ValueError:
        return None


def num_de(txt):
    m = re.search(r"\d+", txt or "")
    return m.group(0).zfill(4) if m else None


def conferir(pasta, cfg=None, hoje=None):
    cfg = {**PADRAO_CFG, **(cfg or {})}
    hoje = hoje or date.today()
    regs = ler_pasta(pasta)
    por_num = {}
    for r in regs:
        por_num.setdefault(r["numero"].zfill(4), []).append(r)
    out = []

    def p(r, classe, msg):
        out.append({"arquivo": r["arquivo"], "numero": r["numero"], "classe": classe, "mensagem": msg})

    for n, lista in por_num.items():
        if len(lista) > 1:
            for r in lista:
                p(r, "numero_duplicado", "o número %s aparece em %d arquivos" % (n, len(lista)))
    for r in regs:
        c = r["campos"]
        for campo in CAMPOS:
            if not c.get(norm(campo)):
                p(r, "campo_faltando", "falta o campo %s" % campo)
        for sec in SECOES:
            txt = r["secoes"].get(norm(sec), "").strip()
            if not txt:
                p(r, "campo_faltando", "falta a seção %s" % sec)
            elif any(m in txt for m in MARCAS_MODELO):
                p(r, "campo_faltando", "a seção %s ainda tem o texto do modelo" % sec)
        alt = r["secoes"].get(norm("Alternativas consideradas"), "")
        if alt.strip():
            itens = [re.sub(r"^[-*\d.\s]+", "", l).strip() for l in alt.splitlines()]
            itens = [i for i in itens if norm(i).rstrip(".") not in {norm(v) for v in VAZIO}]
            if not itens:
                p(r, "sem_alternativa", "nenhuma alternativa registrada")
        st = norm(c.get("status", ""))
        if st and st not in STATUS:
            p(r, "status_invalido", "status '%s' não é um de: %s" % (c["status"], ", ".join(STATUS)))
        origem = num_de(c.get("substitui", ""))
        if origem:
            if origem not in por_num:
                p(r, "substituicao_sem_origem", "diz que substitui %s, que não existe" % origem)
            else:
                antigo = por_num[origem][0]
                if norm(antigo["campos"].get("status", "")) != "substituida":
                    p(r, "substituicao_sem_marca",
                      "substitui %s, mas %s não está marcada como substituida" % (origem, origem))
        d = data_de(c.get("data", ""))
        if st == "aceita" and d:
            ultima = data_de(c.get("revisada em", "")) or d
            if (hoje - ultima).days > cfg["revisar_apos_dias"]:
                p(r, "sem_revisao", "aceita há %d dias sem revisão (limite %d)"
                  % ((hoje - ultima).days, cfg["revisar_apos_dias"]))
    return out


def indice(pasta):
    linhas = ["# Índice de decisões", "", "| número | título | status | data |", "|---|---|---|---|"]
    for r in ler_pasta(pasta):
        c = r["campos"]
        linhas.append("| %s | [%s](%s) | %s | %s |" % (r["numero"], r["titulo"], r["arquivo"],
                                                       c.get("status", "?"), c.get("data", "?")))
    destino = os.path.join(pasta, "indice.md")
    open(destino, "w", encoding="utf-8").write("\n".join(linhas) + "\n")
    return destino


def novo(pasta, titulo, resp, substitui=None, hoje=None):
    os.makedirs(pasta, exist_ok=True)
    nums = [int(r["numero"]) for r in ler_pasta(pasta)]
    num = "%04d" % (max(nums, default=0) + 1)
    extra = ""
    if substitui:
        alvo = num_de(substitui)
        extra = "- Substitui: %s\n" % alvo
        for r in ler_pasta(pasta):
            if r["numero"].zfill(4) == alvo:
                f = os.path.join(pasta, r["arquivo"])
                t = open(f, encoding="utf-8").read()
                t = re.sub(r"(?im)^- Status:.*$", "- Status: substituida", t, count=1)
                t = re.sub(r"(?im)^(- Status:.*)$", r"\1\n- Substituída por: %s" % num, t, count=1)
                open(f, "w", encoding="utf-8").write(t)
    caminho = os.path.join(pasta, "%s-%s.md" % (num, slug(titulo)))
    open(caminho, "w", encoding="utf-8").write(
        MODELO.format(num=num, titulo=titulo, data=(hoje or date.today()).isoformat(), resp=resp, extra=extra))
    return caminho


def main(argv=None):
    ap = argparse.ArgumentParser(description="Registros de decisão (ADR): novo, conferir, indice.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("novo")
    a.add_argument("titulo")
    a.add_argument("--pasta", default="decisoes")
    a.add_argument("--responsavel", default="a definir")
    a.add_argument("--substitui")
    b = sub.add_parser("conferir")
    b.add_argument("pasta")
    b.add_argument("--config")
    b.add_argument("--hoje", help="AAAA-MM-DD (para testes)")
    b.add_argument("--ao-avisar", dest="ao_avisar")
    c = sub.add_parser("indice")
    c.add_argument("pasta")
    args = ap.parse_args(argv)
    if args.cmd == "novo":
        print(novo(args.pasta, args.titulo, args.responsavel, args.substitui))
        return 0
    if args.cmd == "indice":
        print(indice(args.pasta))
        return 0
    cfg = json.load(open(args.config, encoding="utf-8")) if args.config else {}
    hoje = date.fromisoformat(args.hoje) if args.hoje else None
    probs = conferir(args.pasta, cfg, hoje)
    for x in probs:
        print("%s [%s] %s" % (x["arquivo"], x["classe"], x["mensagem"]))
        if args.ao_avisar:
            env = {**os.environ, "ARQUIVO": x["arquivo"], "CLASSE": x["classe"], "NUMERO": str(x["numero"])}
            subprocess.run(args.ao_avisar, shell=True, env=env)
    print("%d problema(s) em %d registro(s)" % (len(probs), len(ler_pasta(args.pasta))))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
