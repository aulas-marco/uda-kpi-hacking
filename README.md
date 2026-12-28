# KPI Hacking

Site da disciplina **KPI Hacking: Definindo as Métricas que Realmente Importam**, do IEC PUC Minas. Professor Marco Mendes.

O conteúdo está em Markdown e o site é construído com o [Zensical](https://zensical.org/), no modelo do repositório [workshops-ia-agentica](https://github.com/arkhibr/workshops-ia-agentica).

## Organização do repositório

| Caminho | Conteúdo |
| --- | --- |
| `docs/index.md` | Página inicial com o banner e os cartões definidos no início do arquivo |
| `docs/aulas/` | As seis aulas, uma por arquivo |
| `docs/aplicacao-pratica/` | O caso da distribuidora de material escolar com a solução comentada |
| `docs/referencia/bibliografia.md` | Obras citadas e páginas em que cada uma aparece |
| `docs/assets/images/` | Diagramas e quadros-síntese das aulas em SVG |
| `figuras/quadros-sintese.md` | Registro dos quadros-síntese e da página de cada um |
| `docs/stylesheets/curso.css` | Cores, tipografia, banner e cartões |
| `overrides/` | Modelos da página inicial e da página de erro |
| `mkdocs.yml` | Configuração do site e navegação |
| `tests/` | Conferência de navegação, links, tabelas e bibliografia |

## Trabalhar localmente

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
zensical serve
```

Antes de enviar uma mudança, rode os testes e a construção em modo estrito.

```bash
python3 -m unittest discover -s tests -v
zensical build --strict
```

## Publicação

O site publicado está em <https://aulas-marco.github.io/uda-kpi-hacking/>.

A publicação é automática. Cada envio para a `main` dispara o workflow `publicar-site.yml`, que roda os testes e a construção em modo estrito antes de publicar no GitHub Pages. Um pull request passa pelas mesmas conferências e não publica.
