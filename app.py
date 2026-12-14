from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/parceiros')
def parceiros():
    return render_template('parceiros.html')

@app.route('/servico')
def servico():
    return render_template('servico.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)