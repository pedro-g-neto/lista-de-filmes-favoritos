from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = 'pedro_gomes_de_andrade_neto'


def get_filmes():
    return session.get('filmes', [])

def add_filme(titulo):
    filmes = get_filmes()
    filmes.append(titulo)
    session['filmes'] = filmes

def remove_filme(indice):
    filmes = get_filmes()
    if 0 <= indice < len(filmes):
        filmes.pop(indice)
        session['filmes'] = filmes

def contar_filmes(filmes):
    contagem = len(filmes)
    return contagem

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        if titulo:
            add_filme(titulo)
            return redirect(url_for('sucesso'))
    
    filmes = get_filmes()
    contagem = contar_filmes(filmes)
    return render_template('index.html', filmes=filmes, contagem=contagem)

@app.route('/remover/<int:indice>')
def remover(indice):
    remove_filme(indice)
    return redirect(url_for('index'))

@app.route('/sucesso')
def sucesso():
    return render_template('sucesso.html')

if __name__ == '__main__':
    app.run(debug=True)

