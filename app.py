from flask import Flask, render_template, redirect, request, flash
import requests

ENDPOINT_API = "https://api.thecatapi.com/v1/images/search"

app = Flask(__name__)

@app.route('/', methods = ['GET'])
def index():
    return render_template("index.html")

@app.route('/gato', methods=['GET','POST'])
def gato():
    if request.method == 'GET':
        return redirect('/')
    
    nome = request.form.get('nome', None)

    if not nome:
        erro = ("ERRO!Você precisa digitar um nome!")
        return render_template('index.html', erro=erro)
    
    resposta = requests.get(ENDPOINT_API)

    if resposta.status_code == 200:
        dados = resposta.json() #JSON para dicionario 
        url_imagem = dados[0]['url']
    else:
        flash("Os gatos estão dormindo!Volte mais tarde.")
        return redirect('/')
    return render_template('index.html', Nome=nome, url_imagem=url_imagem)

if __name__ == '__main__':
    app.run(debug=True)
        