from flask import Flask, jsonify, request
from utils.file_handler import ler_arquivo, escrever_arquivo

app = Flask(__name__)

# ==============================
# CRUD INSTITUIÇÕES (JSON)
# ==============================

@app.route("/instituicoes", methods=["GET"])
def listar_instituicoes():
    return jsonify(ler_arquivo("instituicoes.json"))


@app.route("/instituicoes", methods=["POST"])
def criar_instituicao():
    dados = ler_arquivo("instituicoes.json")
    nova = request.json

    nova["id"] = len(dados) + 1
    dados.append(nova)

    escrever_arquivo("instituicoes.json", dados)

    return jsonify(nova), 201


@app.route("/instituicoes/<int:id>", methods=["PUT"])
def atualizar_instituicao(id):
    dados = ler_arquivo("instituicoes.json")

    for inst in dados:
        if inst["id"] == id:
            inst.update(request.json)
            escrever_arquivo("instituicoes.json", dados)
            return jsonify(inst)

    return jsonify({"erro": "Instituição não encontrada"}), 404


@app.route("/instituicoes/<int:id>", methods=["DELETE"])
def deletar_instituicao(id):
    dados = ler_arquivo("instituicoes.json")
    nova_lista = [i for i in dados if i["id"] != id]

    escrever_arquivo("instituicoes.json", nova_lista)

    return jsonify({"mensagem": "Instituição removida com sucesso"})


# ==============================
# CRUD USUÁRIOS (JSON)
# ==============================

@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify(ler_arquivo("usuarios.json"))


@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    dados = ler_arquivo("usuarios.json")
    novo = request.json

    novo["id"] = len(dados) + 1
    dados.append(novo)

    escrever_arquivo("usuarios.json", dados)

    return jsonify(novo), 201


@app.route("/usuarios/<int:id>", methods=["PUT"])
def atualizar_usuario(id):
    dados = ler_arquivo("usuarios.json")

    for user in dados:
        if user["id"] == id:
            user.update(request.json)
            escrever_arquivo("usuarios.json", dados)
            return jsonify(user)

    return jsonify({"erro": "Usuário não encontrado"}), 404


@app.route("/usuarios/<int:id>", methods=["DELETE"])
def deletar_usuario(id):
    dados = ler_arquivo("usuarios.json")
    nova_lista = [u for u in dados if u["id"] != id]

    escrever_arquivo("usuarios.json", nova_lista)

    return jsonify({"mensagem": "Usuário removido com sucesso"})


# ==============================

if __name__ == "__main__":
    app.run(debug=True)