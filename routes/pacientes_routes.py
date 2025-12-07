import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'pacientes.json')

# Funções auxiliares para ler e salvar
def carregar_pacientes():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_pacientes():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(pacientes, f, indent=4, ensure_ascii=False)

pacientes_bp = Blueprint('pacientes', __name__)

# Carrega a lista
pacientes = carregar_pacientes()

# --------------------------------------
# LISTAR TODOS
# --------------------------------------
@pacientes_bp.route('/pacientes', methods=['GET'])
def listar_pacientes():
    return jsonify(pacientes)

# --------------------------------------
# BUSCAR POR ID
# --------------------------------------
@pacientes_bp.route('/pacientes/<int:id>', methods=['GET'])
def buscar_paciente(id):
    paciente = next((p for p in pacientes if p["id"] == id), None)

    if paciente is None:
        return jsonify({"erro": "Paciente não encontrado"}), 404

    return jsonify(paciente)

# --------------------------------------
# CRIAR
# --------------------------------------
@pacientes_bp.route('/pacientes', methods=['POST'])
def criar_paciente():
    dados = request.get_json()

    if not dados or "nome" not in dados or "cpf" not in dados:
        return jsonify({"erro": "Nome e CPF são obrigatórios!"}), 400

    # verifica CPF duplicado
    for p in pacientes:
        if p["cpf"] == dados["cpf"]:
            return jsonify({"erro": "CPF já cadastrado!"}), 400

    # novo ID auto-incrementado
    novo_id = 1 if not pacientes else pacientes[-1]["id"] + 1

    novo_paciente = {
        "id": novo_id,
        "nome": dados["nome"],
        "cpf": dados["cpf"]
    }

    pacientes.append(novo_paciente)
    salvar_pacientes()

    return jsonify({"mensagem": "Paciente cadastrado!", "paciente": novo_paciente}), 201

# --------------------------------------
# ATUALIZAR
# --------------------------------------
@pacientes_bp.route('/pacientes/<int:id>', methods=['PUT'])
def atualizar_paciente(id):
    paciente = next((p for p in pacientes if p["id"] == id), None)

    if paciente is None:
        return jsonify({"erro": "Paciente não encontrado"}), 404

    dados = request.get_json()

    if not dados or "nome" not in dados or "cpf" not in dados:
        return jsonify({"erro": "Nome e CPF são obrigatórios!"}), 400

    # CPF duplicado
    for p in pacientes:
        if p["id"] != id and p["cpf"] == dados["cpf"]:
            return jsonify({"erro": "CPF já cadastrado!"}), 400

    paciente["nome"] = dados["nome"]
    paciente["cpf"] = dados["cpf"]

    salvar_pacientes()

    return jsonify({"mensagem": "Paciente atualizado!", "paciente": paciente})

# --------------------------------------
# DELETAR
# --------------------------------------
@pacientes_bp.route('/pacientes/<int:id>', methods=['DELETE'])
def deletar_paciente(id):
    global pacientes

    paciente = next((p for p in pacientes if p["id"] == id), None)

    if paciente is None:
        return jsonify({"erro": "Paciente não encontrado"}), 404

    pacientes = [p for p in pacientes if p["id"] != id]
    salvar_pacientes()

    return jsonify({"mensagem": "Paciente removido!", "paciente": paciente})
