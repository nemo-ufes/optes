import subprocess
from pathlib import Path
from typing import Optional, Dict, Any
import rdflib
import json
import re
from rdflib.namespace import RDF, OWL, RDFS, DCTERMS


def tratar_propriedades_inversas(g: rdflib.Graph) -> rdflib.Graph:
    """
    Varre o grafo em busca de restrições com owl:inverseOf anônimas e as converte 
    em propriedades nomeadas na mesma namespace, gerando o rótulo padrão 'inverseOf(...)'.
    """
    for restriction in list(g.subjects(RDF.type, OWL.Restriction)):
        on_property_nodes = list(g.objects(restriction, OWL.onProperty))
        if on_property_nodes:
            prop_node = on_property_nodes[0]
            # Verifica se a propriedade é um nó anônimo contendo owl:inverseOf
            inverse_of_nodes = list(g.objects(prop_node, OWL.inverseOf))
            if inverse_of_nodes:
                target_prop = inverse_of_nodes[0]
                
                # Extrai a namespace e o nome local da propriedade alvo de forma genérica
                target_str = str(target_prop)
                if "#" in target_str:
                    ns, target_name = target_str.rsplit("#", 1)
                    ns_uri = rdflib.Namespace(ns + "#")
                else:
                    ns, target_name = target_str.rsplit("/", 1)
                    ns_uri = rdflib.Namespace(ns + "/")

                # Define o nome local e a URI da nova propriedade inversa nomeada
                inv_local_name = f"inverseOf_{target_name.replace('.', '_')}"
                inv_prop_uri = ns_uri[inv_local_name]

                # Adiciona a propriedade inversa nomeada ao grafo com o label formatado
                g.add((inv_prop_uri, RDF.type, OWL.ObjectProperty))
                g.add((inv_prop_uri, OWL.inverseOf, target_prop))
                g.add((inv_prop_uri, RDFS.label, rdflib.Literal(f"inverseOf({target_name})", lang="pt-br")))

                # Substitui a referência anônima antiga pela nova propriedade nomeada na restrição
                g.remove((restriction, OWL.onProperty, prop_node))
                g.add((restriction, OWL.onProperty, inv_prop_uri))

    return g

def gerar_documentacao_html(
    tonto_json_path: str = "../tonto.json",
    ttl_dir: str = "./ttl",
    output_docs_dir: str = "./html"
):
    """
    Lê os metadados da ontologia em '../tonto.json', processa exclusivamente
    './ttl/optes.ttl', gera a documentação HTML via pyLODE em './html/optes.html'
    e cria o index.html.
    """
    json_path = Path(tonto_json_path).resolve()
    ttl_path = Path(ttl_dir).resolve()
    docs_path = Path(output_docs_dir).resolve()

    if not json_path.exists():
        raise FileNotFoundError(f"Arquivo tonto.json não encontrado: {json_path}")

    if not ttl_path.exists():
        print(f"Diretório de ontologias TTL não encontrado: {ttl_path}")
        return

    optes_ttl = ttl_path / "optes.ttl"
    if not optes_ttl.exists():
        print(f"Arquivo '{optes_ttl.name}' não encontrado em: {ttl_path}")
        return

    with open(json_path, "r", encoding="utf-8") as f:
        config_tonto: Dict[str, Any] = json.load(f)

    nome_ontologia = config_tonto.get("ontologyName", "")
    sigla_ontologia = config_tonto.get("ontologyAcronym", "")
    proposito_ontologia = config_tonto.get("ontologyPurpose", "")

    if not nome_ontologia or not sigla_ontologia or not proposito_ontologia:
        raise ValueError(
            "Erro: Os campos 'ontologyName', 'ontologyAcronym' e 'ontologyPurpose' são obrigatórios no tonto.json!"
        )

    docs_path.mkdir(parents=True, exist_ok=True)

    nome_modulo = optes_ttl.stem
    arquivo_html_saida = docs_path / "index.html"

    print(f"Processando '{optes_ttl.name}' e gerando documentação HTML com pyLODE...")

    try:
        g = rdflib.Graph()
        g.parse(str(optes_ttl), format="turtle")

        # 1. Trata propriedades inversas anônimas gerando referências limpas
        g = tratar_propriedades_inversas(g)

        # 2. Identifica a URI principal da ontologia e injeta metadados padrão apenas se ausentes
        # ontologias = list(g.subjects(RDF.type, OWL.Ontology))
        # if ontologias:
        #     ont_uri = ontologias[0]
        #     if not list(g.objects(ont_uri, DCTERMS.title)):
        #         g.add((ont_uri, DCTERMS.title, rdflib.Literal(f"{nome_ontologia} ({sigla_ontologia})", lang="pt-br")))
        #     if not list(g.objects(ont_uri, RDFS.comment)) and not list(g.objects(ont_uri, DCTERMS.description)):
        #         g.add((ont_uri, RDFS.comment, rdflib.Literal(proposito_ontologia, lang="pt-br")))
        #     # Evita que o pyLODE liste a sigla como segundo item em Title
        #     g.remove((ont_uri, RDFS.label, None))

        # Salva o TTL temporário tratado
        ttl_temporario = docs_path / f"_temp_{optes_ttl.name}"
        g.serialize(destination=str(ttl_temporario), format="turtle")

        cmd = ["pylode", str(ttl_temporario), "-o", str(arquivo_html_saida)]
        subprocess.run(cmd, check=True, text=True)

        if ttl_temporario.exists():
            ttl_temporario.unlink()

    except subprocess.CalledProcessError as e:
        print(f"Erro ao gerar documentação pyLODE para {optes_ttl.name}: {e}")
    except FileNotFoundError:
        print("Erro: O comando 'pylode' não foi encontrado. Certifique-se de instalar com 'pip install pylode'.")
        return


if __name__ == "__main__":
    
    gerar_documentacao_html()