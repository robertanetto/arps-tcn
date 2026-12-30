import pandas as pd
import os
import json

path = "../dados_originais"
directories = [name for name in os.listdir(path) if os.path.isdir(os.path.join(path, name))]

if not os.path.exists("consolidados"):
    os.mkdir("consolidados")

# Atributos de interesse
ATRIBUTOS = [
    "Estado",
    "Bacia",
    "Nome Poço|Nome Poço ANP",
    "Campo",
    "Período",
    "Óleo (bbl/dia)",
    "Condensado (bbl/dia)",
    "Petróleo (bbl/dia)",
    "Gás Natural (Mm³/dia) Gás Total|Gás Natural (Mm³/dia) Total",
    "Água (bbl/dia)",
]

def estruturar_excel(df: pd.DataFrame, index):
    res = []
    for i, row in df.iterrows():
        content = {}
        for x in index:
            key = str(x).split("|")
            target_key = next((k for k in key if k in row), None)
            if target_key is None:
                raise KeyError(f"Nenhuma coluna encontrada para {key}. Colunas do arquivo: {list(row.index)}")
            content[key[0]] = row[target_key]
        res.append(content)
    return res

def ler_arquivo(path, header=4, index=0):
    df = pd.read_excel(path, header=None)
    prim_header = df.iloc[:, 1].first_valid_index()
    df = pd.read_excel(path, header=prim_header)
    tem_subtitulo = not df.iloc[0].map(
        lambda v: isinstance(v, (int, float)) and not pd.isna(v) # identifica subtítulo
    ).any()

    # Nome da coluna fica "título subtítulo" quando tem o subtítulo.
    # Normaliza espaços e quebras de linha dos nomes.
    subtitulos = df.iloc[0] if tem_subtitulo else [None] * len(df.columns)
    novas_colunas = []
    titulo = ""
    for col, sub in zip(df.columns, subtitulos):
        nome = " ".join(str(col).split())
        if not nome.startswith("Unnamed"):
            titulo = nome
        if isinstance(sub, str) and sub.strip():
            nome = f"{titulo} {' '.join(sub.split())}"
        novas_colunas.append(nome)
    df.columns = novas_colunas

    if tem_subtitulo:
        df = df.drop(index=[df.index[0]])
    return df

def ler_config(origin):
    path_cfg = os.path.join(origin, "config.txt")
    if not os.path.exists(path_cfg):
        return []
    with open(path_cfg, "r", encoding="utf-8") as f:
        return [int(str(x).rstrip()) for x in f.readlines() if str(x).strip()]

def extrair_da_pasta(pasta):
    if os.path.exists(os.path.join(f"consolidados/{pasta}.json")):
        return
    path_prim = os.path.join(path, pasta)
    index = ATRIBUTOS
    config = ler_config(pasta)
    print(pasta)

    res = []
    files = [name for name in os.listdir(path_prim) if "mar" in name.lower() and name.endswith(".xlsx")] # Somente as planilhas com "mar" no nome (poços marítimos/offshore).
    for x in files:
        inner_path = os.path.join(path_prim, x)
        df = ler_arquivo(inner_path, *config)
        res.extend(estruturar_excel(df, index))

    with open(f"consolidados/{pasta}.json", "w+") as f:
        json.dump(res, f, default=str)

def consolidar_dados():
    print("Normalizando arquivos")
    for x in directories:
        extrair_da_pasta(x)

    print("Gerando csv")
    res = []
    for x in sorted(os.listdir("consolidados")):
        with open(os.path.join("consolidados", x)) as f:
            res.extend(json.load(f))

    pd.DataFrame(res).to_csv("res.csv", index=False)

if __name__ == "__main__":
    consolidar_dados()
