"""Coerência do site: navegação, estrutura das páginas, links, tabelas e bibliografia."""

from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"
CONFIG = (RAIZ / "mkdocs.yml").read_text(encoding="utf-8")
PAGINAS = sorted(DOCS.rglob("*.md"))
AULAS = sorted((DOCS / "aulas").glob("*.md"))
CONTEUDO = AULAS + sorted((DOCS / "aplicacao-pratica").glob("*.md"))
SECOES_DA_AULA = (
    "## Aplicação ao seu trabalho",
    "## Exercícios",
    "### Respostas comentadas",
    "## Resumo para consulta",
    "## Para saber mais",
    "## Referências",
)


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


def sem_blocos_de_codigo(texto):
    return re.sub(r"(?ms)^```.*?^```$", "", texto)


def referencias(texto):
    bloco = texto.split("## Referências\n", 1)[1]
    return [linha.strip() for linha in bloco.splitlines() if linha.strip()]


class NavegacaoTest(unittest.TestCase):
    def test_nav_e_disco_tem_as_mesmas_paginas(self):
        no_nav = re.findall(r"(?m):\s+([\w./-]+\.md)\s*$", CONFIG)
        no_disco = [p.relative_to(DOCS).as_posix() for p in PAGINAS]

        self.assertEqual(sorted(no_disco), sorted(no_nav))

    def test_sao_seis_aulas_na_ordem(self):
        numeros = [int(p.name[5:7]) for p in AULAS]

        self.assertEqual([1, 2, 3, 4, 5, 6], numeros)

    def test_cartoes_e_botoes_da_home_levam_a_paginas_existentes(self):
        links = re.findall(r'(?m)^\s+link: "([^"]+)"', ler(DOCS / "index.md"))

        self.assertTrue(links)
        for link in links:
            with self.subTest(link=link):
                self.assertTrue((DOCS / (link.rstrip("/") + ".md")).is_file())


class PaginasTest(unittest.TestCase):
    def test_cada_pagina_de_conteudo_tem_um_so_titulo(self):
        for pagina in CONTEUDO:
            with self.subTest(pagina=pagina.name):
                titulos = re.findall(r"(?m)^# .+$", sem_blocos_de_codigo(ler(pagina)))
                self.assertEqual(1, len(titulos))

    def test_toda_aula_tem_as_secoes_de_estudo(self):
        for pagina in AULAS:
            linhas = ler(pagina).splitlines()
            for secao in SECOES_DA_AULA:
                with self.subTest(pagina=pagina.name, secao=secao):
                    self.assertIn(secao, linhas)

    def test_links_internos_levam_a_arquivos_existentes(self):
        for pagina in PAGINAS:
            for destino in re.findall(r"\]\(([^)#\s]+)", ler(pagina)):
                if destino.startswith(("http://", "https://", "mailto:")):
                    continue
                with self.subTest(pagina=pagina.name, destino=destino):
                    self.assertTrue((pagina.parent / destino).is_file())

    def test_linhas_de_cada_tabela_tem_o_mesmo_numero_de_colunas(self):
        for pagina in PAGINAS:
            colunas = None
            for numero, linha in enumerate(ler(pagina).splitlines(), start=1):
                if not linha.startswith("|"):
                    colunas = None
                    continue
                atual = linha.count("|")
                colunas = colunas or atual
                with self.subTest(pagina=pagina.name, linha=numero):
                    self.assertEqual(colunas, atual)


class BibliografiaTest(unittest.TestCase):
    def test_bibliografia_reune_as_referencias_de_todas_as_paginas(self):
        bibliografia = {
            linha.strip() for linha in ler(DOCS / "referencia" / "bibliografia.md").splitlines()
        }

        for pagina in CONTEUDO:
            for referencia in referencias(ler(pagina)):
                with self.subTest(pagina=pagina.name, referencia=referencia[:60]):
                    self.assertIn(referencia, bibliografia)


class FigurasTest(unittest.TestCase):
    def test_toda_figura_tem_texto_alternativo_e_legenda_numerada(self):
        for pagina in CONTEUDO:
            linhas = ler(pagina).splitlines()
            numero = 0
            for i, linha in enumerate(linhas):
                if not linha.startswith("!["):
                    continue
                numero += 1
                with self.subTest(pagina=pagina.name, figura=numero):
                    self.assertRegex(linha, r"^!\[[^\]]{40,}\]\(\.\./assets/images/[\w-]+\.svg\)$")
                    self.assertTrue(linhas[i + 2].startswith(f"*Figura {numero} — "))

    def test_todo_svg_tem_titulo_e_descricao_e_aparece_em_uma_pagina(self):
        conteudo = "".join(ler(p) for p in CONTEUDO)
        for svg in sorted((DOCS / "assets" / "images").glob("*.svg")):
            with self.subTest(svg=svg.name):
                texto = ler(svg)
                self.assertIn('<title id="title">', texto)
                self.assertIn('<desc id="desc">', texto)
                self.assertEqual(1, conteudo.count(f"images/{svg.name})"))



class ProjetoTest(unittest.TestCase):
    def test_o_zensical_esta_fixado_em_versao_exata(self):
        self.assertRegex(ler(RAIZ / "requirements.txt"), r"(?m)^zensical==\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
