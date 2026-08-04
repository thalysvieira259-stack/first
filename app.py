from flask import Flask, render_template
app = Flask(__name__)
@app.route("/")
def home():
    dados = {
"titulo": "minha aplicação flask",
"descricao": "ambiente de desenvolvimento rodando localmente"
}
    return render_template("index.html", dados=dados)
if  __name__ == "__mai__":
    app.run(debug=True, port=5000)