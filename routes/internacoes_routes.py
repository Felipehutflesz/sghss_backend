import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'internacoes.json')


# Funções auxiliares
def carregar_internacoes():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def salvar_internacoes():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(internacoes, f, indent=4, ensure_ascii=False)


# Blueprint
internacoes_bp = Blueprint('internacoes', __name__)

# Lista simulando banco de dados
internacoes = carregar_internacoes()


# GET - listar todas
@internacoes_bp.route('/internacoes', methods=['GET'])
def listar_internacoes():
    return jsonify(internacoes)


# GET por ID
@internacoes_bp.route('/internacoes/<int:id>', methods=['GET'])
def buscar_internacao(id):
    if id < 0 or id >= len(internacoes):
        return jsonify({"erro": "Internação não encontrada"}), 404

    return jsonify(internacoes[id])


# POST - criar nova internação
@internacoes_bp.route('/internacoes', methods=['POST'])
def criar_internacao():
    nova = request.get_json()

    campos_obrigatorios = ["paciente", "motivo", "data_entrada", "medico_responsavel"]

    if not nova or any(campo not in nova for campo in campos_obrigatorios):
        return jsonify({"erro": "Campos obrigatórios: paciente, motivo, data_entrada, medico_responsavel"}), 400

    internacoes.append(nova)
    salvar_internacoes()

    return jsonify({"mensagem": "Internação registrada!", "internacao": nova}), 201


# PUT - atualizar internação
@internacoes_bp.route('/internacoes/<int:id>', methods=['PUT'])
def atualizar_internacao(id):
    if id < 0 or id >= len(internacoes):
        return jsonify({"erro": "Internação não encontrada"}), 404

    dados = request.get_json()
    internacoes[id] = dados
    salvar_internacoes()

    return jsonify({"mensagem": "Internação atualizada!", "internacao": dados})


# DELETE - remover
@internacoes_bp.route('/internacoes/<int:id>', methods=['DELETE'])
def deletar_internacao(id):
    if id < 0 or id >= len(internacoes):
        return jsonify({"erro": "Internação não encontrada"}), 404

    removida = internacoes.pop(id)
    salvar_internacoes()

    return jsonify({"mensagem": "Internação removida!", "internacao": removida})
