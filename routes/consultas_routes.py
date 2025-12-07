import os
import json
from flask import Blueprint, request, jsonify

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'consultas.json')

def carregar_consultas():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_consultas():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(consultas, f, indent=4, ensure_ascii=False)

consultas_bp = Blueprint('consultas', __name__)

consultas = carregar_consultas()

# GET - listar todas
@consultas_bp.route('/consultas', methods=['GET'])
def listar_consultas():
    return jsonify(consultas)

# GET - por ID
@consultas_bp.route('/consultas/<int:id>', methods=['GET'])
def buscar_consulta(id):
    if id < 0 or id >= len(consultas):
        return jsonify({"erro": "Consulta não encontrada"}), 404
    return jsonify(consultas[id])

# POST - criar
@consultas_bp.route('/consultas', methods=['POST'])
def criar_consulta():
    dados = request.get_json()

    if not dados or 'paciente' not in dados or 'medico' not in dados or 'especialidade' not in dados or 'data' not in dados:
        return jsonify({"erro": "Paciente, médico, especialidade e data são obrigatórios"}), 400

    consultas.append(dados)
    salvar_consultas()

    return jsonify({"mensagem": "Consulta criada!", "consulta": dados}), 201

# PUT - atualizar
@consultas_bp.route('/consultas/<int:id>', methods=['PUT'])
def atualizar_consulta(id):
    if id < 0 or id >= len(consultas):
        return jsonify({"erro": "Consulta não encontrada"}), 404

    dados = request.get_json()

    if not dados or 'paciente' not in dados or 'medico' not in dados or 'especialidade' not in dados or 'data' not in dados:
        return jsonify({"erro": "Paciente, médico, especialidade e data são obrigatórios"}), 400

    consultas[id] = dados
    salvar_consultas()

    return jsonify({"mensagem": "Consulta atualizada!", "consulta": dados})

# DELETE - remover
@consultas_bp.route('/consultas/<int:id>', methods=['DELETE'])
def deletar_consulta(id):
    if id < 0 or id >= len(consultas):
        return jsonify({"erro": "Consulta não encontrada"}), 404

    removida = consultas.pop(id)
    salvar_consultas()

    return jsonify({"mensagem": "Consulta removida!", "consulta": removida})

