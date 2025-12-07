import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'usuarios.json')

def carregar_usuarios():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_usuarios():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

usuarios_bp = Blueprint('usuarios', __name__)

usuarios = carregar_usuarios()

# ROTA DE CADASTRO
@usuarios_bp.route('/usuarios', methods=['POST'])
def cadastrar_usuario():
    dados = request.get_json()

    if not dados or 'email' not in dados or 'senha' not in dados:
        return jsonify({"erro": "Email e senha são obrigatórios"}), 400

    for u in usuarios:
        if u["email"] == dados["email"]:
            return jsonify({"erro": "Usuário já existe"}), 400

    usuarios.append(dados)
    salvar_usuarios()

    return jsonify({"mensagem": "Usuário cadastrado!", "usuario": dados}), 201

# ROTA DE LOGIN
@usuarios_bp.route('/login', methods=['POST'])
def login():
    dados = request.get_json()

    if not dados or 'email' not in dados or 'senha' not in dados:
        return jsonify({"erro": "Email e senha são obrigatórios"}), 400

    for u in usuarios:
        if u["email"] == dados["email"] and u["senha"] == dados["senha"]:
            return jsonify({"mensagem": "Login realizado com sucesso!"})

    return jsonify({"erro": "Credenciais inválidas"}), 401

