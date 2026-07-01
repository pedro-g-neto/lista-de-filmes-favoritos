from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = 'pedro_gomes_de_andrade_neto'


def get_filmes():
    return session.get('filmes', [])

def add_filmes(titulo):
    filmes = get_filmes()
    filmes.append(titulo)
    session['filmes'] = filmes

def remove_filme(indice):
    filmes = get_filmes()
    if 0 <= indice < len(filmes):
        filmes.pop(indice)
        session['filmes'] = filmes