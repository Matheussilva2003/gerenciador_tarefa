from flask import Flask, render_template
from flask_login import LoginManager, login_required, login_user
from flask_bcrypt import Bcrypt
from models import db, Usuario
from forms import FormLogin, FormCadastro


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///banco.db'
app.config['SECRET_KEY'] = 'minha_chave_secreta'


db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

bcrypt = Bcrypt(app)


@login_manager.user_loader
def load_usuario(id_usuario):
    return Usuario.query.get(int(id_usuario))


@app.route("/")
def inicio():
    return "Sistema funcionando"


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    form = FormCadastro()

    if form.validate_on_submit():

        usuario = Usuario(
            nome=form.nome.data,
            email=form.email.data,
            senha=form.senha.data
        )

        db.session.add(usuario)
        db.session.commit()

        return "Cadastro realizado"

    return render_template("cadastro.html", form=form)


@app.route("/entrar", methods=["GET", "POST"])
def entrar():

    form = FormLogin()

    if form.validate_on_submit():

        usuario = Usuario.query.filter_by(
            email=form.email.data
        ).first()

        if usuario:
            login_user(usuario)
            return "Entrou no sistema"

    return render_template("login.html", form=form)


@app.route("/perfil")
@login_required
def perfil():
    return "Perfil do usuário"


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)