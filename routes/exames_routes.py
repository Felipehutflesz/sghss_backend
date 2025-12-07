import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'exames.json')

# Funções auxiliares
def carregar_exames():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_exames():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(exames, f, indent=4, ensure_ascii=False)

# Blueprint
exames_bp = Blueprint('exames', __name__)

# Lista simulando o banco
exames = carregar_exames()

# GET - todos os exames
@exames_bp.route('/exames', methods=['GET'])
def listar_exames():
    return jsonify(exames)

# GET por ID
@exames_bp.route('/exames/<int:id>', methods=['GET'])
def buscar_exame(id):
    if id < 0 or id >= len(exames):
        return jsonify({"erro": "Exame não encontrado"}), 404
    return jsonify(exames[id])

# POST - criar exame
@exames_bp.route('/exames', methods=['POST'])
def criar_exame():
    novo = request.get_json()

    if not novo or 'tipo' not in novo or 'paciente' not in novo or 'medico' not in novo:
        return jsonify({"erro": "Campos obrigatórios: tipo, paciente e medico"}), 400

    exames.append(novo)
    salvar_exames()

    return jsonify({"mensagem": "Exame cadastrado!", "exame": novo}), 201

# PUT - atualizar exame
@exames_bp.route('/exames/<int:id>', methods=['PUT'])
def atualizar_exame(id):
    if id < 0 or id >= len(exames):
        return jsonify({"erro": "Exame não encontrado"}), 404

    dados = request.get_json()
    if not dados or 'tipo' not in dados or 'paciente' not in dados or 'medico' not in dados:
        return jsonify({"erro": "Campos obrigatórios: tipo, paciente e medico"}), 400

    exames[id] = dados
    salvar_exames()

    return jsonify({"mensagem": "Exame atualizado!", "exame": exames[id]})

# DELETE - remover exame
@exames_bp.route('/exames/<int:id>', methods=['DELETE'])
def deletar_exame(id):
    if id < 0 or id >= len(exames):
        return jsonify({"erro": "Exame não encontrado"}), 404

    removido = exames.pop(id)
    salvar_exames()

    return jsonify({"mensagem": "Exame removido!", "exame": removido})
