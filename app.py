from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# Rota da página inicial (Home)
@app.route('/')
def home():
    ano = datetime.now().year
    return render_template('home.html', anoAtual=ano)

# Rota da página Serviços
@app.route('/servicos')
def servicos():
    ano = datetime.now().year
    return render_template('servicos.html', anoAtual=ano)

# Rota da página Sobre Nós
@app.route('/sobre')
def sobre():
    ano = datetime.now().year
    return render_template('sobre.html', anoAtual=ano)

# Rota da página Nossos Parceiros
@app.route('/parceiros')
def parceiros():
    ano = datetime.now().year
    return render_template('parceiros.html', anoAtual=ano)

if __name__ == '__main__':
    app.run(debug=True)