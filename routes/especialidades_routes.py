import os
import json
from flask import Blueprint, request, jsonify

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'especialidades.json')

def carregar_especialidades():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_especialidades():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(especialidades, f, indent=4, ensure_ascii=False)

especialidades_bp = Blueprint('especialidades', __name__)

especialidades = carregar_especialidades()

# GET - listar todas
@especialidades_bp.route('/especialidades', methods=['GET'])
def listar_especialidades():
    return jsonify(especialidades)

# GET - por ID
@especialidades_bp.route('/especialidades/<int:id>', methods=['GET'])
def buscar_especialidade(id):
    if id < 0 or id >= len(especialidades):
        return jsonify({"erro": "Especialidade não encontrada"}), 404
    return jsonify(especialidades[id])

# POST - criar
@especialidades_bp.route('/especialidades', methods=['POST'])
def criar_especialidade():
    dados = request.get_json()

    if not dados or 'nome' not in dados:
        return jsonify({"erro": "Nome da especialidade é obrigatório"}), 400

    especialidades.append(dados)
    salvar_especialidades()

    return jsonify({"mensagem": "Especialidade criada!", "especialidade": dados}), 201

# PUT - atualizar
@especialidades_bp.route('/especialidades/<int:id>', methods=['PUT'])
def atualizar_especialidade(id):
    if id < 0 or id >= len(especialidades):
        return jsonify({"erro": "Especialidade não encontrada"}), 404

    dados = request.get_json()

    if not dados or 'nome' not in dados:
        return jsonify({"erro": "Nome da especialidade é obrigatório"}), 400

    especialidades[id] = dados
    salvar_especialidades()

    return jsonify({"mensagem": "Especialidade atualizada!", "especialidade": dados})

# DELETE - remover
@especialidades_bp.route('/especialidades/<int:id>', methods=['DELETE'])
def deletar_especialidade(id):
    if id < 0 or id >= len(especialidades):
        return jsonify({"erro": "Especialidade não encontrada"}), 404

    removida = especialidades.pop(id)
    salvar_especialidades()

    return jsonify({"mensagem": "Especialidade removida!", "especialidade": removida})
