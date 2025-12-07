import os
import json
from flask import Blueprint, request, jsonify

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'prontuarios.json')

def carregar_prontuarios():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_prontuarios():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(prontuarios, f, indent=4, ensure_ascii=False)

prontuarios_bp = Blueprint('prontuarios', __name__)

prontuarios = carregar_prontuarios()

# GET - listar todos
@prontuarios_bp.route('/prontuarios', methods=['GET'])
def listar_prontuarios():
    return jsonify(prontuarios)

# GET - por ID
@prontuarios_bp.route('/prontuarios/<int:id>', methods=['GET'])
def buscar_prontuario(id):
    if id < 0 or id >= len(prontuarios):
        return jsonify({"erro": "Prontuário não encontrado"}), 404
    return jsonify(prontuarios[id])

# POST - criar
@prontuarios_bp.route('/prontuarios', methods=['POST'])
def criar_prontuario():
    dados = request.get_json()

    if not dados or 'paciente' not in dados or 'medico' not in dados or 'diagnostico' not in dados or 'prescricao' not in dados or 'data' not in dados:
        return jsonify({"erro": "Todos os campos são obrigatórios"}), 400

    prontuarios.append(dados)
    salvar_prontuarios()

    return jsonify({"mensagem": "Prontuário criado!", "prontuario": dados}), 201

# PUT - atualizar
@prontuarios_bp.route('/prontuarios/<int:id>', methods=['PUT'])
def atualizar_prontuario(id):
    if id < 0 or id >= len(prontuarios):
        return jsonify({"erro": "Prontuário não encontrado"}), 404

    dados = request.get_json()

    if not dados or 'paciente' not in dados or 'medico' not in dados or 'diagnostico' not in dados or 'prescricao' not in dados or 'data' not in dados:
        return jsonify({"erro": "Todos os campos são obrigatórios"}), 400

    prontuarios[id] = dados
    salvar_prontuarios()

    return jsonify({"mensagem": "Prontuário atualizado!", "prontuario": dados})

# DELETE - remover
@prontuarios_bp.route('/prontuarios/<int:id>', methods=['DELETE'])
def deletar_prontuario(id):
    if id < 0 or id >= len(prontuarios):
        return jsonify({"erro": "Prontuário não encontrado"}), 404

    removido = prontuarios.pop(id)
    salvar_prontuarios()

    return jsonify({"mensagem": "Prontuário removido!", "prontuario": removido})
