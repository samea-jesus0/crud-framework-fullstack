from flask import Blueprint, jsonify, render_template, request

from services.UsuarioService import usuario_service


usuario_bp = Blueprint("usuario", __name__)


@usuario_bp.route("/", methods=["GET"])
def index():
    users = usuario_service.get_all_usuarios()
    return render_template("index.html", users=users, selected_user=None, message=None)


@usuario_bp.route("/usuarios", methods=["GET"])
def get_usuarios():
    users = usuario_service.get_all_usuarios()
    return jsonify(users), 200


@usuario_bp.route("/usuario/<cpf>", methods=["GET"])
def get_usuario_by_cpf(cpf):
    user = usuario_service.get_usuario_by_cpf(cpf)
    if not user:
        return jsonify({"message": "Usuario nao encontrado"}), 404

    return jsonify(user.to_dict()), 200


@usuario_bp.route("/usuario", methods=["POST"])
def create_usuario():
    data = request.get_json(silent=True) or request.form

    id_usuario = data.get("id_usuario", "").strip()
    nome = data.get("nome", "").strip()
    email = data.get("email", "").strip()
    senha = data.get("senha", "").strip()
    cpf = data.get("cpf", "").strip()

    if not all([id_usuario, nome, email, senha, cpf]):
        return jsonify({"message": "Campos obrigatorios faltando"}), 400

    created = usuario_service.create_usuario(id_usuario, nome, email, senha, cpf)
    if not created:
        return jsonify({"message": "CPF ja cadastrado"}), 409

    if request.is_json:
        return jsonify(created.to_dict()), 201

    users = usuario_service.get_all_usuarios()
    return render_template(
        "index.html",
        users=users,
        selected_user=None,
        message="Usuario criado com sucesso",
    ), 201


@usuario_bp.route("/usuario/busca", methods=["POST"])
def buscar_usuario_form():
    cpf = request.form.get("cpf", "").strip()
    user = usuario_service.get_usuario_by_cpf(cpf)
    users = usuario_service.get_all_usuarios()

    if user:
        return render_template(
            "index.html",
            users=users,
            selected_user=user.to_dict(),
            message=None,
        ), 200

    return render_template(
        "index.html",
        users=users,
        selected_user=None,
        message="Usuario nao encontrado",
    ), 404


@usuario_bp.route("/usuario/delete", methods=["POST"])
def delete_usuario_form():
    cpf = request.form.get("cpf", "").strip()
    deleted = usuario_service.delete_usuario_by_cpf(cpf)
    users = usuario_service.get_all_usuarios()

    if deleted:
        return render_template(
            "index.html",
            users=users,
            selected_user=None,
            message="Usuario deletado com sucesso",
        ), 200

    return render_template(
        "index.html",
        users=users,
        selected_user=None,
        message="Usuario nao encontrado",
    ), 404


@usuario_bp.route("/usuario/<cpf>", methods=["DELETE"])
def delete_usuario_by_cpf(cpf):
    deleted = usuario_service.delete_usuario_by_cpf(cpf)

    if not deleted:
        return jsonify({"message": "Usuario nao encontrado"}), 404

    return jsonify({"message": "Usuario deletado com sucesso"}), 200
