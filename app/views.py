from app import app
from flask import render_template, url_for

@app.route('/')
def homepage():
    nome = 'Feliphe'
    idade = 25
    cidade = 'São Paulo'

    return render_template('index.html', nome=nome, idade=idade, cidade=cidade)

@app.route('/contatos/')
def novapag():
    context = {
        'nome': 'Feliphe',
        'idade': 25,
        'cidade': 'São Paulo'
    }

    return render_template('nova_pagina.html', context=context)
