import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'atendimentos.json')

# Funções auxiliares
def carregar_atendimentos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_atendimentos():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(atendimentos, f, indent=4, ensure_ascii=False)

# Blueprint
atendimentos_bp = Blueprint('atendimentos', __name__)

# Lista simulando o banco
atendimentos = carregar_atendimentos()

# ------- ROTAS -------

# GET - listar todos
@atendimentos_bp.route('/atendimentos', methods=['GET'])
def listar_atendimentos():
    return jsonify(atendimentos)



# GET por ID
@atendimentos_bp.route('/atendimentos/<int:id>', methods=['GET'])
def buscar_atendimento(id):
    if id < 0 or id >= len(atendimentos):
        return jsonify({"erro": "Atendimento não encontrado"}), 404

    return jsonify(atendimentos[id])

# POST - criar atendimento
@atendimentos_bp.route('/atendimentos', methods=['POST'])
def criar_atendimento():
    novo_atendimento = request.get_json()

    if not novo_atendimento or 'paciente' not in novo_atendimento or 'medico' not in novo_atendimento:
        return jsonify({"erro": "É obrigatório informar paciente e médico!"}), 400

    atendimentos.append(novo_atendimento)
    salvar_atendimentos()

    return jsonify({"mensagem": "Atendimento criado!", "atendimento": novo_atendimento}), 201

# PUT - atualizar
@atendimentos_bp.route('/atendimentos/<int:id>', methods=['PUT'])
def atualizar_atendimento(id):
    if id < 0 or id >= len(atendimentos):
        return jsonify({"erro": "Atendimento não encontrado"}), 404

    dados = request.get_json()

    if not dados or 'paciente' not in dados or 'medico' not in dados:
        return jsonify({"erro": "É obrigatório informar paciente e médico!"}), 400

    atendimentos[id] = dados
    salvar_atendimentos()

    return jsonify({"mensagem": "Atendimento atualizado!", "atendimento": atendimentos[id]})


# DELETE - remover
@atendimentos_bp.route('/atendimentos/<int:id>', methods=['DELETE'])
def deletar_atendimento(id):
    if id < len(atendimentos):
        removido = atendimentos.pop(id)
        salvar_atendimentos()

        return jsonify({"mensagem": "Atendimento removido!", "atendimento": removido})

    return jsonify({"erro": "Atendimento não encontrado"}), 404
