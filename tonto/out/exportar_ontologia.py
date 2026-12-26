import json
import subprocess
import shutil
from pathlib import Path
from typing import Optional, Dict, Any
import rdflib
import re
from rdflib.namespace import OWL, RDF, RDFS, DCTERMS, VANN

_PREFIX_OUTPUT_DIR = "./diagramas"
_PREFIX_NUCLEO = "/nucleo"
_PREFIX_RECEITAS = "/receitas"
_PREFIX_DESPESAS = "/despesas"
_PREFIX_OUTPUT_DICIONARIO = "./dicionario_de_conceitos"

def converter_svg_para_pdf(svg_path: Path, pdf_path: Path) -> None:
    """
    Converte um SVG em PDF, preservando o formato vetorial.

    Prioriza o Inkscape. Caso não esteja instalado, tenta usar o CairoSVG
    (biblioteca Python).
    """
    inkscape = shutil.which("inkscape")

    if inkscape:
        subprocess.run(
            [
                inkscape,
                str(svg_path),
                "--export-type=pdf",
                f"--export-filename={pdf_path}",
            ],
            check=True,
            text=True,
        )
        return

    try:
        import cairosvg
    except ImportError as exc:
        raise RuntimeError(
            "Não foi possível gerar o PDF: instale o Inkscape ou a biblioteca "
            "CairoSVG (pip install cairosvg)."
        ) from exc

    cairosvg.svg2pdf(
        url=str(svg_path),
        write_to=str(pdf_path),
    )


def exportar_diagramas_com_tonto_view(input_path: str, output_dir: Optional[str] = None, output_name: Optional[str] = None, view_file: Optional[str] = None):
    """
    Gera diagramas SVG a partir de um arquivo .tonto utilizando o tonto-view via npx.
    
    :param input_path: Caminho para o arquivo de entrada (.tonto)
    :param output_dir: Diretório onde o arquivo de saída será salvo (opcional)
    :param output_name: Nome personalizado para o arquivo de saída sem extensão (opcional)
    :param view_file: Caminho para o arquivo de arranjo .tontoview (opcional)
    """
    input_file = Path(input_path).resolve()

    if not input_file.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {input_file}")

    # Define o diretório de saída padrão caso não seja fornecido (ex: diretório atual ou do arquivo)
    out_dir = Path(output_dir).resolve() if output_dir else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Define o nome do arquivo de saída (usa o nome do arquivo .tonto por padrão se não especificado)
    base_name = output_name if output_name else input_file.stem
    svg_output = out_dir / f"{base_name}.svg"
    pdf_output = out_dir / f"{base_name}.pdf"

    try:
        print(f"Processando visualização para: {input_file.name}")

        # Monta a base do comando
        cmd_parts = ["npx", "tonto-view", str(input_file), "--svg"]
        
        # Adiciona o arquivo de visualização (.tontoview) se fornecido
        if view_file and Path(view_file).exists():
            cmd_parts.extend(["--view", str(view_file)])

        print("Gerando arquivo SVG...")
        # Junta os comandos em uma string para rodar com shell=True
        cmd_str = " ".join([f'"{p}"' if " " in p else p for p in cmd_parts])
        
        with open(svg_output, "w", encoding="utf-8") as f_svg:
            subprocess.run(cmd_str, shell=True, stdout=f_svg, check=True, text=True)
            
        print(f"SVG salvo em: {svg_output}")
        converter_svg_para_pdf(svg_output, pdf_output)
        print(f"PDF salvo em: {pdf_output}")

    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar o tonto-view: {e}")
    except FileNotFoundError:
        print("Erro: O comando 'npx' não foi encontrado no PATH. Verifique se o Node.js está instalado.")

def exportarNucleo():
    exportar_diagramas_com_tonto_view(
                input_path="../src/nucleo/nucleo.tonto",
                output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_NUCLEO,
                view_file="../src/nucleo/views/nucleo.tontoview"
    )

def exportarReceitas():
    exportar_diagramas_com_tonto_view(
                input_path="../src/bases/receitas/receitas.tonto",
                output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_RECEITAS,
                view_file="../src/bases/receitas/views/versoes_da_view/receitas_SEM_atributos.tontoview"
        )
    exportar_diagramas_com_tonto_view(
            input_path="../src/bases/receitas/receitas.tonto",
            output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_RECEITAS,
            output_name="receitas-atributos",
            view_file="../src/bases/receitas/views/versoes_da_view/receitas_COM_atributos.tontoview"
        )


def exportarDespesas():
    exportar_diagramas_com_tonto_view(
                input_path="../src/bases/despesas/despesas.tonto",
                output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_DESPESAS,
                output_name="despesas",
                view_file="../src/bases/despesas/views/versoes_da_view/despesas.tontoview"
        )
    exportar_diagramas_com_tonto_view(
                input_path="../src/bases/despesas/despesas.tonto",
                output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_DESPESAS,
                output_name="despesas-atributos",
                view_file="../src/bases/despesas/views/versoes_da_view/despesas-atributos.tontoview"
        )
    exportar_diagramas_com_tonto_view(
                    input_path="../src/bases/despesas/despesas.tonto",
                    output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_DESPESAS,
                    output_name="despesas-conceitos-centrais",
                    view_file="../src/bases/despesas/views/versoes_da_view/despesas-conceitos-centrais.tontoview"
        )
    exportar_diagramas_com_tonto_view(
                        input_path="../src/bases/despesas/despesas.tonto",
                        output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_DESPESAS,
                        output_name="despesas-tipos-de-registro",
                        view_file="../src/bases/despesas/views/versoes_da_view/despesas-tipos-de-registro.tontoview"
            )
    exportar_diagramas_com_tonto_view(
                        input_path="../src/bases/despesas/despesas.tonto",
                        output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_DESPESAS,
                        output_name="despesas-classificadores",
                        view_file="../src/bases/despesas/views/versoes_da_view/despesas-classificadores.tontoview"
            )

def exportarOptes():
    exportar_diagramas_com_tonto_view(
                input_path="../src/optes.tonto",
                output_dir=_PREFIX_OUTPUT_DIR,
                output_name="optes",
                view_file="../src/views/optes.tontoview"
        )


def exportarAdminPublica():
    exportar_diagramas_com_tonto_view(
                input_path="../src/nucleo/admin-publica.tonto",
                output_dir=_PREFIX_OUTPUT_DIR+_PREFIX_NUCLEO,
                output_name="admin-publica",
                view_file="../src/nucleo/views/admin-publica.tontoview"
        )

def exportarDiagramas():
    exportarNucleo()
    exportarReceitas()
    exportarDespesas()
    exportarOptes()

    exportarAdminPublica()



def _escapar_turtle_string(texto: str) -> str:
    """Escapa aspas e quebras de linha para literais Turtle seguros."""
    if not texto:
        return ""
    return (
        texto.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", " ")
        .replace("\r", " ")
        .strip()
    )

def exportar_ontologia_operacional(
    src_dir: str = "../src",
    output_dir: str = "./ttl",
    tonto_json_path: str = "../tonto.json",
) -> None:
    """Exporta src/optes.tonto para Turtle, atualiza metadados e mantém owl:Ontology após os prefixos."""
    optes_file = Path(src_dir).resolve() / "optes.tonto"
    out_dir_path = Path(output_dir).resolve()
    json_path = Path(tonto_json_path).resolve()

    if not optes_file.exists():
        raise FileNotFoundError(f"Arquivo optes.tonto não encontrado em: {optes_file}")
    if not json_path.exists():
        raise FileNotFoundError(f"Arquivo tonto.json não encontrado em: {json_path}")

    config_tonto: Dict[str, Any] = json.loads(json_path.read_text(encoding="utf-8"))
    ontology_name = config_tonto.get("ontologyName", "")
    ontology_acronym = config_tonto.get("ontologyAcronym", "")
    authors: list[str] = config_tonto.get("authors", [])
    titulo_completo = f"{ontology_name} ({ontology_acronym})".strip()

    out_dir_path.mkdir(parents=True, exist_ok=True)
    ttl_file = out_dir_path / "optes.ttl"

    try:
        cmd = f'npx tonto gufo "{optes_file}" "--out-dir={out_dir_path}"'
        subprocess.run(cmd, shell=True, check=True, text=True)

        # --- Pós-processamento do arquivo .ttl ---
        if ttl_file.exists():
            conteudo = ttl_file.read_text(encoding="utf-8")

            # 1. Garante que o prefixo dcterms existe no cabeçalho
            if "@prefix dcterms:" not in conteudo:
                conteudo = re.sub(
                    r"(@prefix\s+owl:.*?\n)",
                    r"\1@prefix dcterms: <http://purl.org/dc/terms/> .\n",
                    conteudo,
                    count=1,
                )

            # 2. Função que altera apenas o bloco 'a owl:Ontology'
            def atualizar_bloco_ontologia(match: re.Match) -> str:
                bloco = match.group(0)
                novo_comment = f'rdfs:comment "O título completo da ontologia OPTES é \'{titulo_completo}\'"'

                # Substitui o rdfs:comment existente (ou adiciona se não houver)
                if re.search(r"rdfs:comment\s+", bloco):
                    bloco = re.sub(
                        r'rdfs:comment\s+(?:""".*?"""|".*?")(?:@[a-zA-Z-]+|\^\^[^\s;.,]+)?',
                        novo_comment,
                        bloco,
                        count=1,
                        flags=re.DOTALL,
                    )
                else:
                    bloco = re.sub(
                        r"(a\s+owl:Ontology\s*;)",
                        rf"\1\n    {novo_comment} ;",
                        bloco,
                        count=1,
                    )

                # # Adiciona dcterms:creator antes do ponto final do bloco
                # if authors:
                #     autores_formatados = ", ".join(f'"{autor}"' for autor in authors)
                #     bloco = re.sub(
                #         r"\s*\.\s*$",
                #         f" ;\n    dcterms:creator {autores_formatados} .\n",
                #         bloco,
                #     )

                return bloco

            # Localiza desde a URI sujeito até o '.' que encerra a declaração da owl:Ontology
            conteudo = re.sub(
                r"^[^\s#][^\n]*?\ba\s+owl:Ontology\b.*?\s*\.\s*$",
                atualizar_bloco_ontologia,
                conteudo,
                count=1,
                flags=re.MULTILINE | re.DOTALL,
            )

            ttl_file.write_text(conteudo, encoding="utf-8")


    except subprocess.CalledProcessError as e:
        print(f"Erro ao exportar a ontologia para Turtle: {e}")
    except FileNotFoundError:
        print("Erro: O comando 'npx' não foi encontrado no PATH. Verifique se o Node.js está instalado.")
        




def escapar_latex(texto: str) -> str:
  """Escapa caracteres especiais do LaTeX para evitar erros de compilação."""
  if not texto:
    return ""
  substituicoes = {
      "\\": r"\textbackslash{}",
      "&": r"\&",
      "%": r"\%",
      "$": r"\$",
      "#": r"\#",
      "_": r"\_",
      "{": r"\{",
      "}": r"\}",
      "~": r"\textasciitilde{}",
      "^": r"\textasciicircum{}",
  }
  for char, sub in substituicoes.items():
    texto = texto.replace(char, sub)
  # Normaliza quebras de linha e espaços múltiplos para manter a tabela limpa
  return " ".join(texto.split())


def gerar_dicionario_latex(
    caminho_tonto: str, caminho_saida: str, idioma_preferido: str = "pt"
):
  """Lê um arquivo .tonto, extrai conceitos/classes com seus comentários

  (incluindo múltiplas linhas sob @pt-br, @en ou continuações) e gera o arquivo
  de saída com as linhas da tabela LaTeX no mesmo formato.
  """
  conteudo = Path(caminho_tonto).read_text(encoding="utf-8")

  estereotipos_classe = (
      r"(?:kind|subkind|role|phase|mixin|roleMixin|phaseMixin|"
      r"category|relator|mode|quality|quantity|collective|event|"
      r"situation|process|datatype|enumeration|type|abstract)"
  )

  padrao_bloco = re.compile(
      rf"(?ms)((?:^[ \t]*///[^\n]*\n)+)[ \t]*{estereotipos_classe}\s+([A-Za-z_][A-Za-z0-9_]*)\b"
  )

  idioma_alvo = idioma_preferido.lower().replace("_", "-")
  linhas_tabela = []
  vistos = set()

  for match in padrao_bloco.finditer(conteudo):
    bloco_comentarios, nome_classe = match.groups()
    if nome_classe in vistos:
      continue
    vistos.add(nome_classe)

    linhas_doc = [
        re.sub(r"^[ \t]*///[ \t]?", "", linha).strip()
        for linha in bloco_comentarios.splitlines()
    ]

    # Agrupa descrições por idioma (ex: 'pt-br', 'en', ou 'sem_idioma')
    # suportando múltiplas linhas com a mesma tag e linhas seguintes sem tag
    descricoes_por_idioma: dict[str, list[str]] = {}
    idioma_atual: str | None = None

    for linha_doc in linhas_doc:
      if not linha_doc:
        continue

      m_lang = re.match(r"^@([A-Za-z-]+)\s*(.*)$", linha_doc)
      if m_lang:
        tag_lang = m_lang.group(1).lower()
        texto_lang = m_lang.group(2).strip()
        idioma_atual = tag_lang
        if texto_lang:
          descricoes_por_idioma.setdefault(idioma_atual, []).append(texto_lang)
      else:
        alvo_grupo = idioma_atual if idioma_atual is not None else "sem_idioma"
        descricoes_por_idioma.setdefault(alvo_grupo, []).append(linha_doc)

    # Seleciona as linhas correspondentes ao idioma_preferido (ex: 'pt' -> 'pt-br', 'pt', etc.)
    partes_idioma_preferido: list[str] = []
    for tag, trechos in descricoes_por_idioma.items():
      if tag == idioma_alvo or tag.startswith(f"{idioma_alvo}-"):
        partes_idioma_preferido.extend(trechos)

    if partes_idioma_preferido:
      comentario_escolhido = " ".join(partes_idioma_preferido)
    elif idioma_alvo in descricoes_por_idioma:
      comentario_escolhido = " ".join(descricoes_por_idioma[idioma_alvo])
    elif "sem_idioma" in descricoes_por_idioma:
      comentario_escolhido = " ".join(descricoes_por_idioma["sem_idioma"])
    else:
      comentario_escolhido = ""

    label_str = escapar_latex(nome_classe)
    comment_str = escapar_latex(comentario_escolhido)

    linha = f"\\seqsplit{{{label_str}}} &\n{comment_str} \n\\\\ \\hline\n"
    linhas_tabela.append((nome_classe, linha))

  linhas_ordenadas = [linha for _, linha in sorted(linhas_tabela, key=lambda x: x[0])]

  saida_path = Path(caminho_saida)
  saida_path.parent.mkdir(parents=True, exist_ok=True)
  saida_path.write_text("\n".join(linhas_ordenadas), encoding="utf-8")

  print(
      f"Arquivo '{caminho_saida}' gerado com sucesso ({len(linhas_ordenadas)}"
      " classes processadas)."
  )


def gerar_dicionarios():
   file_in = "nucleo"
   gerar_dicionario_latex(
      caminho_tonto=f"../src/nucleo/{file_in}.tonto", caminho_saida= f"{_PREFIX_OUTPUT_DICIONARIO}/{file_in}.tex"
  )
   file_in = "receitas"
   gerar_dicionario_latex(
      caminho_tonto=f"../src/bases/receitas/{file_in}.tonto", caminho_saida= f"{_PREFIX_OUTPUT_DICIONARIO}/{file_in}.tex"
  )
   file_in = "despesas"
   gerar_dicionario_latex(
      caminho_tonto=f"../src/bases/despesas/{file_in}.tonto", caminho_saida= f"{_PREFIX_OUTPUT_DICIONARIO}/{file_in}.tex"
  )



# Exemplo de uso:
if __name__ == "__main__":
    exportarDiagramas()
    exportar_ontologia_operacional()
    gerar_dicionarios()
    