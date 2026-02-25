import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(BASE_DIR)

def ler_arquivo(nome_arquivo):
    caminho = os.path.join(BASE_DIR, "data", nome_arquivo)

    if not os.path.exists(caminho):
        return []

    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)


def escrever_arquivo(nome_arquivo, dados):
    caminho = os.path.join(BASE_DIR, "data", nome_arquivo)

    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)