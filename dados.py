import json
import os

ARQUIVO = "biblioteca.json"

def carregar_do_arquivo():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_no_arquivo(biblioteca):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(biblioteca, f, ensure_ascii=False, indent=2)
