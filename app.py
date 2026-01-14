from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy 

app = Flask(__name__)

# Configuração do Banco de Dados
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo (Tabela)
class Livro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    nota = db.Column(db.Float, nullable=False)
    comentario = db.Column(db.String(250), nullable=True)

# --- ROTA PRINCIPAL (Cadastrar e Listar) ---
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        titulo = request.form.get("titulo")
        autor = request.form.get("autor")
        nota = request.form.get("nota")
        comentario = request.form.get("comentario")

        novo_livro = Livro(
            titulo=titulo, 
            autor=autor, 
            nota=float(nota), 
            comentario=comentario
        )
        
        db.session.add(novo_livro)
        db.session.commit()
        return redirect(url_for("index"))

    livros = Livro.query.all()
    return render_template("index.html", livros=livros)

# --- ROTA DE EXCLUIR (Esta estava faltando!) ---
@app.route("/delete/<int:livro_id>")
def delete(livro_id):
    livro = Livro.query.get_or_404(livro_id)
    db.session.delete(livro)
    db.session.commit()
    return redirect(url_for("index"))

# --- ROTA DE EDITAR (Adaptada para funcionar na mesma página) ---
@app.route("/editar/<int:livro_id>", methods=["POST"])
def editar(livro_id):
    livro = Livro.query.get_or_404(livro_id)
    
    # Atualiza os dados com o que veio do Modal
    livro.titulo = request.form.get("titulo")
    livro.autor = request.form.get("autor")
    livro.nota = float(request.form.get("nota"))
    livro.comentario = request.form.get("comentario")

    db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)