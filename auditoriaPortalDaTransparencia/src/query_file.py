from pathlib import Path
import pandas as pd
import numpy as np
import csv
from tqdm import tqdm
from datetime import datetime
_LIMIT_NULOS_POR_COLUNA = 50
_LIMIT_DISTINTOS_POR_COLUNA = 50
_CHUNKSIZE = 100000  # Tamanho do bloco em linhas para leitura eficiente de arquivos >1GB sem estourar a memória

# Tentativa de importação das bibliotecas para conversão de PDF
try:
  import markdown
  from weasyprint import HTML
  SUPORTE_PDF = True
except ImportError:
  SUPORTE_PDF = False


def detectar_delimitador(caminho_arquivo, n_linhas=5):
    """Lê as primeiras linhas do arquivo para detectar se o delimitador é ',' ou ';'."""
    caminho = Path(caminho_arquivo)
    try:
        with open(caminho, 'r', encoding='utf-8', errors='ignore') as f:
            amostra = "".join([f.readline() for _ in range(n_linhas)])
        
        # Tenta usar o Sniffer do Python para identificar o delimitador entre ',' e ';'
        sniffer = csv.Sniffer()
        delimitador = sniffer.sniff(amostra, delimiters=',;').delimiter
        return delimitador
    except Exception:
        # Fallback seguro: conta qual caractere aparece mais na primeira linha
        primeira_linha = amostra.split('\n')[0] if amostra else ""
        if primeira_linha.count(';') > primeira_linha.count(','):
            return ';'
        return ','

def analisar_arquivo_gigante_local(caminho_arquivo, caminho_saida="./generated"):
  """Lê e audita um arquivo local massivo (>1GB) de forma otimizada, dividindo

  o processamento em blocos (chunks) para evitar overflow de memória RAM e numérica.
  Caso ocorra erro em uma linha ou bloco, o erro é printado, registrado e a execução continua.
  """
  caminho = Path(caminho_arquivo)
  if not caminho.exists():
    print(f"❌ [Erro] O arquivo local '{caminho_arquivo}' não foi encontrado.")
    return None, 0, [], ["Arquivo local não encontrado."]

  #Detecta o delimitador automaticamente antes de ler com o Pandas
  delimitador_detectado = detectar_delimitador(caminho)
  print(f"\nIniciando leitura e auditoria local do arquivo: {caminho.name}")

  total_linhas = 0
  colunas_ordenadas = None
  erros_estrutura = []
  erros_execucao = []
  
  # Acumuladores globais em memória segura para estatísticas consistentes
  nulos_dict = {}
  zeros_dict = {}
  distintos_sets = {}
  stats_acumuladores = {}

  # Leitura particionada (chunking) ideal para arquivos >1GB
  try:
    with pd.read_csv(caminho, chunksize=_CHUNKSIZE, low_memory=False, encoding='utf-8', sep=delimitador_detectado, on_bad_lines='skip') as reader:
      for chunk_idx, chunk in enumerate(tqdm(reader, desc=f"📥 Lendo blocos do arquivo <{caminho_arquivo}>", unit="chunk")):
        try:
          # Converte strings vazias ou com apenas espaços em NaN:
          chunk = chunk.replace(r'^\s*$', np.nan, regex=True)
          if colunas_ordenadas is None:
            colunas_ordenadas = sorted(chunk.columns)
            for col in colunas_ordenadas:
              nulos_dict[col] = 0
              zeros_dict[col] = 0
              distintos_sets[col] = set()
              stats_acumuladores[col] = {"valores_numericos": [], "tamanhos_texto": []}

          # Verificação básica de consistência estrutural entre os blocos
          if sorted(chunk.columns) != colunas_ordenadas:
            msg_erro = f"Divergência estrutural detectada no bloco {chunk_idx}: as colunas diferem do cabeçalho inicial."
            erros_estrutura.append(msg_erro)
            print(f"⚠️ [Aviso] {msg_erro}")
            continue

          total_linhas += len(chunk)

          # Processamento incremental por coluna em cada chunk com tratamento de erro por linha/coluna
          for col in colunas_ordenadas:
            try:
              serie = chunk[col]
              nulos_dict[col] += int(serie.isna().sum())

              try:
                serie_val_str = serie.astype(str).str.strip().str.replace(',', '.', regex=False)
                zeros_dict[col] += int((pd.to_numeric(serie_val_str, errors='coerce') == 0.0).sum())
              except Exception:
                zeros_dict[col] += int((serie == 0).sum())

              # Amostragem segura de valores distintos para não estourar memória com cardinality alta
              valores_unicos_chunk = serie.dropna().unique()
              if len(distintos_sets[col]) < 10000:  # Teto de segurança para conjuntos de cardinalidade
                for val in valores_unicos_chunk:
                  distintos_sets[col].add(val)

              # Coleta amostras para estatísticas sem overflow
              serie_limpa = serie.dropna()
              if len(serie_limpa) > 0:
                serie_str = serie_limpa.astype(str).str.strip().str.replace(',', '.', regex=False)
                serie_num = pd.to_numeric(serie_str, errors='coerce')

                if serie_num.notna().all() and len(serie_num) > 0:
                  vals_num = serie_num.astype(np.float64).values
                  stats_acumuladores[col]["valores_numericos"].extend(vals_num[:1000])
                else:
                  tamanhos = serie_limpa.astype(str).str.len().astype(np.int64).values
                  stats_acumuladores[col]["tamanhos_texto"].extend(tamanhos[:1000])

            except Exception as e_col:
              msg_col_erro = f"Erro ao processar a coluna '{col}' no bloco {chunk_idx}: {e_col}"
              erros_execucao.append(msg_col_erro)
              print(f"❌ [Erro na Coluna] {msg_col_erro}")

        except Exception as e_chunk:
          msg_chunk_erro = f"Erro ao processar o bloco {chunk_idx}: {e_chunk}"
          erros_execucao.append(msg_chunk_erro)
          print(f"❌ [Erro no Bloco] {msg_chunk_erro}")
          continue

  except Exception as e:
    msg_leitura = f"Falha crítica ao processar o arquivo local: {e}"
    print(f"❌ [Erro de Leitura] {msg_leitura}")
    erros_execucao.append(msg_leitura)

  # Consolidação dos erros em arquivo de texto no mesmo path de caminho_saida
  todos_os_erros = erros_estrutura + erros_execucao
  if todos_os_erros:
    try:
      diretorio_saida = Path(caminho_saida)
      diretorio_saida.mkdir(parents=True, exist_ok=True)
      nome_arquivo_erros = f"{caminho.stem}_erros.txt"
      caminho_completo_erros = diretorio_saida / nome_arquivo_erros
      caminho_completo_erros.write_text("\n".join(todos_os_erros), encoding="utf-8")
      print(f"📝 Arquivo de erros gerado com sucesso em: '{caminho_completo_erros}'")
    except Exception as e_err_file:
      print(f"❌ Erro ao salvar o arquivo de erros: {e_err_file}")

  # Consolidação final das estatísticas garantindo consistência e prevenção contra overflow
  analise_colunas = {}
  print("📊 Consolidando estatísticas finais...")

  for col in colunas_ordenadas:
    try:
      nulos = nulos_dict[col]
      zeros = zeros_dict[col]
      distintos = len(distintos_sets[col])

      perc_nulos = (nulos / total_linhas * 100) if total_linhas > 0 else 0
      perc_zeros = (zeros / total_linhas * 100) if total_linhas > 0 else 0

      provavel_enum = (distintos <= _LIMIT_DISTINTOS_POR_COLUNA or (distintos / total_linhas < 0.05)) if total_linhas > 0 else False
      alerta_caso_1 = (nulos > _LIMIT_NULOS_POR_COLUNA) or (zeros > _LIMIT_NULOS_POR_COLUNA)
      alerta_caso_2 = (distintos > _LIMIT_DISTINTOS_POR_COLUNA)

      stats_col = None
      dados_col = stats_acumuladores[col]

      if dados_col["valores_numericos"]:
        arr_num = np.array(dados_col["valores_numericos"], dtype=np.float64)
        stats_col = {
            "tipo_estatistica": "numerica",
            "minimo": float(arr_num.min()),
            "maximo": float(arr_num.max()),
            "media": round(float(arr_num.mean()), 2),
            "mediana": float(np.median(arr_num)),
            "desvio_padrao": round(float(arr_num.std(ddof=0)), 2) if len(arr_num) > 1 else 0.0
        }
      elif dados_col["tamanhos_texto"]:
        arr_tam = np.array(dados_col["tamanhos_texto"], dtype=np.int64)
        stats_col = {
            "tipo_estatistica": "texto",
            "min_length": int(arr_tam.min()),
            "max_length": int(arr_tam.max()),
            "mean_length": round(float(arr_tam.mean()), 2),
            "std_length": round(float(arr_tam.std(ddof=0)), 2) if len(arr_tam) > 1 else 0.0
        }

      analise_colunas[col] = {
          "valores_nulos": nulos,
          "valores_zeros": zeros,
          "porcentagem_nulos": round(perc_nulos, 2),
          "porcentagem_zeros": round(perc_zeros, 2),
          "valores_distintos": distintos,
          "provavel_enum": provavel_enum,
          "alerta_caso_1": alerta_caso_1,
          "alerta_caso_2": alerta_caso_2,
          "estatisticas_coluna": stats_col,
          "status_analise": "sucesso"
      }
    except Exception:
      analise_colunas[col] = {"status_analise": "insuficiente"}

  return analise_colunas, total_linhas, colunas_ordenadas, erros_estrutura


def identificar_colunas_mesmas_estatisticas(analise_colunas):
  """Agrupa colunas que possuem exatamente as mesmas métricas e estatísticas

  de dados, permitindo detectar colunas duplicadas com nomes diferentes.
  """
  mapa_stats = {}
  for col_nome, metricas in analise_colunas.items():
    if metricas.get("status_analise") == "sucesso":
      stats_dict = metricas.get("estatisticas_coluna")
      stats_items = frozenset(stats_dict.items()) if stats_dict else None
      sig = (
          metricas.get("valores_nulos"),
          metricas.get("valores_zeros"),
          metricas.get("porcentagem_nulos"),
          metricas.get("porcentagem_zeros"),
          metricas.get("valores_distintos"),
          stats_items
      )
      mapa_stats.setdefault(sig, []).append(col_nome)

  return [cols for cols in mapa_stats.values() if len(cols) > 1]


def gerar_relatorio_arquivo_local(
    caminho_arquivo,
    nome_arquivo_saida="relatorio_arquivo_local.md",
    caminho_saida="./generated"
):
  """Executa a leitura local do arquivo, valida estruturas, processa estatísticas

  sem desperdício de memória e gera o relatório completo em Markdown e PDF.
  """
  analise_colunas, total_linhas, colunas_ordenadas, erros_estrutura = analisar_arquivo_gigante_local(
      caminho_arquivo, caminho_saida=caminho_saida
  )

  if not analise_colunas or total_linhas == 0:
    print("❌ Impossível gerar relatório devido à ausência de dados ou falha na leitura.")
    return

  colunas_mesmas_stats = identificar_colunas_mesmas_estatisticas(analise_colunas)

  stats_arq = Path(caminho_arquivo).stat()
  ts_criacao = getattr(stats_arq, "st_birthtime", stats_arq.st_ctime)
  data_criacao_arquivo = datetime.fromtimestamp(ts_criacao).strftime("%d/%m/%Y às %H:%M:%S")

  # Montagem do Relatório em Markdown
  linhas = []
  linhas.append(f"# Relatório de Auditoria com Arquivo Local")
  linhas.append(f"\n- **Data/Hora de Criação do Arquivo:** `{data_criacao_arquivo}`")
  linhas.append(f"\n- **Caminho do Arquivo:** `{caminho_arquivo}`")
  linhas.append(f"- **Total de Linhas Auditadas:** `{total_linhas}`")
  linhas.append(f"- **Total de Colunas:** `{len(colunas_ordenadas)}`\n")
  linhas.append("---")

  # Seção de Erros de Estrutura
  linhas.append("\n## 🛠️ Conferência de Erros na Estrutura do Arquivo\n")
  if erros_estrutura:
    linhas.append("> **⚠️ Foram encontrados os seguintes problemas estruturais:**\n")
    for err in erros_estrutura:
      linhas.append(f"> - ❌ {err}")
  else:
    linhas.append("> ✅ **Nenhum erro estrutural detectado.** A consistência das colunas foi mantida em todos os blocos do arquivo.\n")
  linhas.append("---")

  # Seção de Qualidade de Colunas
  linhas.append("\n## 📋 Qualidade e Estatísticas das Colunas\n")
  for idx, (col_name, metricas) in enumerate(analise_colunas.items(), 1):
    if not metricas or metricas.get("status_analise") == "insuficiente":
      linhas.append(f"{idx}. `{col_name}` ➔ *Erro ao processar métricas da coluna.*")
    else:
      tags = []
      if metricas.get("provavel_enum"):
        tags.append("🟢 [Enum]")
      if metricas.get("alerta_caso_1"):
        tags.append("⚠️ [Caso 1: >50 Nulos/Zeros]")
      if metricas.get("alerta_caso_2"):
        tags.append("⚠️ [Caso 2: >50 Distintos]")
      
      tag_str = " " + " ".join(tags) if tags else ""
      stats = metricas.get("estatisticas_coluna")
      stats_str = ""
      
      if stats:
        if stats["tipo_estatistica"] == "numerica":
          stats_str = f" | 📊 **Numérica:** [Mín: {stats['minimo']}, Máx: {stats['maximo']}, Média: {stats['media']}, DesvPad: {stats['desvio_padrao']}]"
        else:
          stats_str = f" | 📝 **Texto:** [Tam Mín: {stats['min_length']}, Tam Máx: {stats['max_length']}, Média: {stats['mean_length']}]"

      linhas.append(
          f"{idx}. `{col_name}` ➔ "
          f"Nulos: **{metricas.get('porcentagem_nulos')}%** | "
          f"Zeros: **{metricas.get('porcentagem_zeros')}%** | "
          f"Distintos: **{metricas.get('valores_distintos')}**{tag_str}{stats_str}"
      )

  if colunas_mesmas_stats:
    linhas.append("\n---")
    linhas.append("\n> **⚠️ Aviso: Colunas com exatamente as mesmas estatísticas de dados (possíveis colunas duplicadas com nomes diferentes):**\n")
    for grupo_cols in colunas_mesmas_stats:
      linhas.append(f"> - `{'`, `'.join(grupo_cols)}`\n")

  conteudo_md = "\n".join(linhas)

  # Salvando os arquivos gerados
  try:
    diretorio = Path(caminho_saida)
    diretorio.mkdir(parents=True, exist_ok=True)

    caminho_completo_md = diretorio / nome_arquivo_saida
    caminho_completo_md.write_text(conteudo_md, encoding="utf-8")
    print(f"\n📄 Relatório Markdown salvo com sucesso em: '{caminho_completo_md}'")

    if SUPORTE_PDF:
      conteudo_html = markdown.markdown(conteudo_md, extensions=["fenced_code", "tables"])
      html_completo = f"""
          <!DOCTYPE html>
          <html lang="pt-BR">
          <head>
              <meta charset="UTF-8">
              <style>
                  body {{ font-family: Helvetica, Arial, sans-serif; margin: 30px; color: #333; line-height: 1.5; font-size: 13px; }}
                  h1 {{ color: #004080; border-bottom: 2px solid #004080; padding-bottom: 5px; font-size: 20px; }}
                  h2 {{ color: #0059b3; margin-top: 25px; font-size: 16px; }}
                  hr {{ border: 0; border-top: 1px solid #ddd; margin: 15px 0; }}
                  code {{ background: #f6f8fa; padding: 2.3px 4px; border-radius: 3px; font-size: 11px; }}
              </style>
          </head>
          <body>
              {conteudo_html}
          </body>
          </html>
          """
      caminho_completo_pdf = diretorio / Path(nome_arquivo_saida).with_suffix(".pdf").name
      HTML(string=html_completo).write_pdf(caminho_completo_pdf)
      print(f"📑 Relatório PDF gerado com sucesso em: '{caminho_completo_pdf}'")

  except Exception as e:
    print(f"❌ Erro ao salvar os arquivos de relatório: {e}")



_PREFIXO_SAIDA = "generated/analise_de_arquivos/"

def analisar_arquivo_base_de_receitas():
  gerar_relatorio_arquivo_local(
      caminho_arquivo="arquivos/receitas-2025.csv",
      nome_arquivo_saida="analise_receitas-2025.md",
      caminho_saida=_PREFIXO_SAIDA+ "receitas/"
  )

def analisar_arquivos_base__de_despesas():
  path_saida = _PREFIXO_SAIDA + "despesas/"
  # gerar_relatorio_arquivo_local(
  #         caminho_arquivo="arquivos/orcamentosexecucoes-2025.csv",
  #         nome_arquivo_saida="analise_orcamentosExecucoes-2025.md",
  #         caminho_saida=path_saida
  #     )
  gerar_relatorio_arquivo_local(
          caminho_arquivo="arquivos/restosapagar-2024.csv",
          nome_arquivo_saida="analise_restosapagar-2024.md",
          caminho_saida=path_saida
      )
  gerar_relatorio_arquivo_local(
          caminho_arquivo="arquivos/orcamentosdespesa-2025.csv",
          nome_arquivo_saida="analise_orcamentosDespesa-2025.md",
          caminho_saida=path_saida
      )
  gerar_relatorio_arquivo_local(
            caminho_arquivo="arquivos/despesas-2025.csv",
            nome_arquivo_saida="analise_despesas-2025.md",
            caminho_saida=path_saida
        )

if __name__ == "__main__":
  analisar_arquivo_base_de_receitas()
  analisar_arquivos_base__de_despesas()