from flask import Flask, url_for, render_template

# inicializacao
app = Flask(__name__)


# rotas
@app.route("/")
def ola_mundo():
    titulo = "Gestao de Usuarios"
    usuarios = [
        {"nome": "Guilherme", "menbro_ativo":True},
        {"nome":"Joao", "menbro_ativo":False},
        {"nome":"Maria", "menbro_ativo":False},
    ]
    return render_template('index.html', titulo=titulo, usuarios=usuarios)


@app.route("/sobre")
def pagina_sobre():
    return """
         <b>ProgramadorPython</b>: assista os videos no
         <a href="https://youtube.com/@progamadorpython">Canal no youtube</a>
        """


# execucao
app.run(debug=True)