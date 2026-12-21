# nenhuma dependência: só a biblioteca padrão do Python 3.9+
import os, subprocess, sys, tempfile, unittest
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import adr

RAIZ = os.path.join(os.path.dirname(__file__), "..")
HOJE = date(2027, 6, 1)


def reg(num="0001", status="aceita", data="2027-05-01", resp="Ana", alt="- A: não escolhida.", extra="", ctx="Contexto."):
    r = "- Responsável: %s\n" % resp if resp else ""
    return "# %s Titulo\n\n- Status: %s\n- Data: %s\n%s%s\n## Contexto\n%s\n\n## Decisão\nFeito.\n\n## Alternativas consideradas\n%s\n\n## Consequências\nTudo.\n" % (
        num, status, data, r, extra, ctx, alt)


class Pasta:
    def __init__(self, **arquivos):
        self.d = tempfile.mkdtemp()
        for nome, txt in arquivos.items():
            open(os.path.join(self.d, nome.replace("_", "-", 1) + ".md"), "w", encoding="utf-8").write(txt)


def classes(**arq):
    p = Pasta(**arq)
    return sorted((x["classe"]) for x in adr.conferir(p.d, {}, HOJE))


class Spec(unittest.TestCase):
    def test_1_registro_completo_nao_avisa(self):
        self.assertEqual(classes(**{"0001_ok": reg()}), [])

    def test_2_campo_faltando(self):
        self.assertEqual(classes(**{"0001_x": reg(resp="")}), ["campo_faltando"])

    def test_2b_secao_vazia(self):
        self.assertEqual(classes(**{"0001_x": reg(ctx="")}), ["campo_faltando"])

    def test_2c_texto_do_modelo_nao_preenchido(self):
        p = Pasta()
        adr.novo(p.d, "Algo", "Ana", hoje=HOJE)
        self.assertEqual({x["classe"] for x in adr.conferir(p.d, {}, HOJE)}, {"campo_faltando"})

    def test_3_sem_alternativa(self):
        self.assertEqual(classes(**{"0001_x": reg(alt="Nenhuma.")}), ["sem_alternativa"])
        self.assertEqual(classes(**{"0001_x": reg(alt="- ")}), ["sem_alternativa"])
        self.assertEqual(classes(**{"0001_x": reg(alt="")}), ["campo_faltando"])

    def test_4_status_invalido(self):
        self.assertEqual(classes(**{"0001_x": reg(status="aprovada")}), ["status_invalido"])

    def test_5_substituicao_sem_origem(self):
        self.assertEqual(classes(**{"0001_x": reg(extra="- Substitui: 0009\n")}), ["substituicao_sem_origem"])

    def test_6_substituicao_sem_marca(self):
        self.assertEqual(classes(**{"0001_a": reg(), "0002_b": reg("0002", extra="- Substitui: 0001\n")}),
                         ["substituicao_sem_marca"])

    def test_6b_substituicao_certa_nao_avisa(self):
        self.assertEqual(classes(**{"0001_a": reg(status="substituida"), "0002_b": reg("0002", extra="- Substitui: 0001\n")}), [])

    def test_7_sem_revisao(self):
        self.assertEqual(classes(**{"0001_x": reg(data="2026-08-01")}), ["sem_revisao"])
        self.assertEqual(classes(**{"0001_x": reg(data="2026-08-01", extra="- Revisada em: 2027-05-20\n")}), [])

    def test_7b_so_aceita_vence(self):
        self.assertEqual(classes(**{"0001_x": reg(status="proposta", data="2026-08-01")}), [])

    def test_8_numero_duplicado(self):
        self.assertEqual(classes(**{"0001_a": reg(), "0001_b": reg()}), ["numero_duplicado", "numero_duplicado"])


class Comandos(unittest.TestCase):
    def test_novo_numera_e_substitui(self):
        p = Pasta(**{"0001_a": reg()})
        novo = adr.novo(p.d, "Trocar o banco", "Ana", substitui="0001", hoje=HOJE)
        self.assertTrue(os.path.basename(novo).startswith("0002-trocar-o-banco"))
        self.assertIn("- Substitui: 0001", open(novo, encoding="utf-8").read())
        antigo = open(os.path.join(p.d, "0001-a.md"), encoding="utf-8").read()
        self.assertIn("- Status: substituida", antigo)
        self.assertIn("- Substituída por: 0002", antigo)

    def test_indice(self):
        p = Pasta(**{"0001_a": reg()})
        txt = open(adr.indice(p.d), encoding="utf-8").read()
        self.assertIn("| 0001 | [Titulo](0001-a.md) | aceita | 2027-05-01 |", txt)

    def test_exemplo_completo(self):
        r = subprocess.run([sys.executable, os.path.join(RAIZ, "adr.py"), "conferir",
                            os.path.join(RAIZ, "exemplo", "decisoes"), "--config", os.path.join(RAIZ, "config.json"),
                            "--hoje", "2027-06-01"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        for classe in ["sem_alternativa", "campo_faltando", "status_invalido", "substituicao_sem_marca",
                       "substituicao_sem_origem", "sem_revisao"]:
            self.assertIn("[%s]" % classe, r.stdout)
        self.assertIn("6 problema(s) em 6 registro(s)", r.stdout)
        self.assertNotIn("0001-banco-unico-para-pedidos.md [", r.stdout)

    def test_ao_avisar_roda_um_comando_por_problema(self):
        p = Pasta(**{"0001_x": reg(status="aprovada")})
        saida = os.path.join(p.d, "avisos.txt")
        r = subprocess.run([sys.executable, os.path.join(RAIZ, "adr.py"), "conferir", p.d, "--hoje", "2027-06-01",
                            "--ao-avisar", 'echo "$CLASSE $NUMERO" >> "%s"' % saida], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertEqual(open(saida).read().strip(), "status_invalido 0001")

    def test_pasta_limpa_sai_zero(self):
        p = Pasta(**{"0001_x": reg()})
        r = subprocess.run([sys.executable, os.path.join(RAIZ, "adr.py"), "conferir", p.d, "--hoje", "2027-06-01"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
