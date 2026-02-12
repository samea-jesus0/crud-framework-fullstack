from flask import Flask

from controllers.UsuarioController import usuario_bp


app = Flask(__name__, template_folder="views")
app.register_blueprint(usuario_bp)


if __name__ == "__main__":
    app.run(debug=True)
