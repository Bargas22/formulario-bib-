

from flask import Flask, jsonify, request, render_template, redirect, url_for

import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/')
def hello():
    return render_template('index.html', livros=biblioteca)

@app.route('/novo-livro', methods=['GET', 'POST'])
def novo_livro():
    if request.method == 'POST':
        livro = {
            'isbn': request.form.get('isbn'),
            'titulo': request.form.get('titulo'),
            'autor': request.form.get('autor'),
            'genero': request.form.get('genero'),
            'ano_publicacao': request.form.get('ano_publicacao'),
            'editora': request.form.get('editora'),
            'paginas': request.form.get('paginas'),
            'status': request.form.get('status'),
            'localizacao': request.form.get('localizacao'),
        }
        biblioteca.append(livro)
        dados.salvar_no_arquivo(biblioteca)
        return render_template('novo_livro.html', mensagem='Livro cadastrado com sucesso!', sucesso=True)
    return render_template('novo_livro.html')

@app.route('/name/<nome>', methods=['GET', 'POST'])
def name(nome):
   return f"Olá, eu não sou o {nome}"

@app.route('/biblioteca', methods=['GET', 'POST'])
@app.route('/biblioteca/<isbn>', methods=['GET', 'DELET', 'PUT'])
def manipula_livros(isbn = None):
    if request.method == 'GET': #get
        if isbn:
            for l in biblioteca:
                if l['isbn'] == isbn:
                    return jsonify(l)
            return jsonify("message: livro não localizado"), 404
        else:
            return jsonify(biblioteca), 200
        
    elif request.method == 'POST': #post
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return jsonify("message: livro cadastrado com sucesso"), 201
    
    elif request.method == 'DELETE': #delet
        for l in biblioteca:
            if l['isbn'] == isbn:
              biblioteca.remove(l)
              dados.salvar_no_arquivo(biblioteca)
              return jsonify("message: livro deletado com sucesso"), 200
        return jsonify("message: livro não localizado"), 404
    
    elif request.method == 'PUT': #put
        alteracoes = request.get_json()
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                for key, value in alteracoes.items():
                    livro[key] = value
                dados.salvar_no_arquivo(biblioteca)
                return jsonify("message: livro alterado com sucesso"), 200
        return jsonify("message: livro não localizado"), 404


if __name__ == "__main__":
    app.run(debug=True)