from fastapi import FastAPI, HTTPException
from typing import List
import dados
from models import Livro, LivroUpdate, SimulacaoPeriodo, SimulacaoMeta, MesResultado

app = FastAPI(title="Biblioteca & Planejamento Financeiro API")

@app.get("/livros", response_model=List[Livro])
def listar_livros():
    return dados.carregar()

@app.get("/livros/{isbn}", response_model=Livro)
def buscar_livro(isbn: str):
    biblioteca = dados.carregar()
    livro = next((l for l in biblioteca if l["isbn"] == isbn), None)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    return livro

@app.get("/livros/busca/{termo}", response_model=List[Livro])
def pesquisar_livros(termo: str):
    biblioteca = dados.carregar()
    termo_lower = termo.lower()
    return [l for l in biblioteca if termo_lower in l["titulo"].lower() or termo == l["isbn"]]

@app.post("/livros", response_model=Livro, status_code=201)
def cadastrar_livro(livro: Livro):
    biblioteca = dados.carregar()
    if any(l["isbn"] == livro.isbn for l in biblioteca):
        raise HTTPException(status_code=409, detail="ISBN já cadastrado.")
    biblioteca.append(livro.model_dump())
    dados.salvar(biblioteca)
    return livro

@app.put("/livros/{isbn}", response_model=Livro)
def atualizar_livro(isbn: str, atualizacao: LivroUpdate):
    biblioteca = dados.carregar()
    for livro in biblioteca:
        if livro["isbn"] == isbn:
            for campo, valor in atualizacao.model_dump(exclude_none=True).items():
                livro[campo] = valor
            dados.salvar(biblioteca)
            return livro
    raise HTTPException(status_code=404, detail="Livro não encontrado.")

@app.delete("/livros/{isbn}", status_code=204)
def deletar_livro(isbn: str):
    biblioteca = dados.carregar()
    nova_lista = [l for l in biblioteca if l["isbn"] != isbn]
    if len(nova_lista) == len(biblioteca):
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    dados.salvar(nova_lista)


@app.post("/financeiro/simular-periodo", response_model=List[MesResultado])
def simular_periodo(dados_sim: SimulacaoPeriodo):
    taxa = dados_sim.taxa_mensal / 100
    saldo = dados_sim.inicial
    historico = []
    for mes in range(1, dados_sim.meses + 1):
        rendimento = saldo * taxa
        saldo += rendimento + dados_sim.aporte
        historico.append(MesResultado(mes=mes, rendimento=round(rendimento, 2), saldo=round(saldo, 2)))
    return historico

@app.post("/financeiro/simular-meta", response_model=List[MesResultado])
def simular_meta(dados_sim: SimulacaoMeta):
    if dados_sim.meta <= dados_sim.inicial:
        raise HTTPException(status_code=400, detail="A meta deve ser maior que o valor inicial.")
    taxa = dados_sim.taxa_mensal / 100
    saldo = dados_sim.inicial
    historico = []
    mes = 0
    while saldo < dados_sim.meta:
        mes += 1
        rendimento = saldo * taxa
        saldo += rendimento + dados_sim.aporte
        historico.append(MesResultado(mes=mes, rendimento=round(rendimento, 2), saldo=round(saldo, 2)))
        if mes > 10000:
            raise HTTPException(status_code=400, detail="Meta inatingível com os parâmetros fornecidos.")
    return historico
