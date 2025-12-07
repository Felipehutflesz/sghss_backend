import os
import json
from flask import Blueprint, request, jsonify

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'agendamentos.json')


def carregar_agendamentos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def salvar_agendamentos():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(agendamentos, f, indent=4, ensure_ascii=False)


agendamentos_bp = Blueprint('agendamentos', __name__)

agendamentos = carregar_agendamentos()


# GET - listar todos
@agendamentos_bp.route('/agendamentos', methods=['GET'])
def listar_agendamentos():
    return jsonify(agendamentos)


# GET por ID
@agendamentos_bp.route('/agendamentos/<int:id>', methods=['GET'])
def buscar_agendamento(id):
    if id < 0 or id >= len(agendamentos):
        return jsonify({"erro": "Agendamento não encontrado"}), 404

    return jsonify(agendamentos[id])


# POST - criar agendamento
@agendamentos_bp.route('/agendamentos', methods=['POST'])
def criar_agendamento():
    dados = request.get_json()

    obrigatorios = ['paciente', 'medico', 'data', 'hora', 'status']
    if not dados or any(campo not in dados for campo in obrigatorios):
        return jsonify({"erro": "Todos os campos são obrigatórios"}), 400

    agendamentos.append(dados)
    salvar_agendamentos()

    return jsonify({"mensagem": "Agendamento criado!", "agendamento": dados}), 201


# PUT - atualizar
@agendamentos_bp.route('/agendamentos/<int:id>', methods=['PUT'])
def atualizar_agendamento(id):
    if id < 0 or id >= len(agendamentos):
        return jsonify({"erro": "Agendamento não encontrado"}), 404

    dados = request.get_json()

    obrigatorios = ['paciente', 'medico', 'data', 'hora', 'status']
    if not dados or any(campo not in dados for campo in obrigatorios):
        return jsonify({"erro": "Todos os campos são obrigatórios"}), 400

    agendamentos[id] = dados
    salvar_agendamentos()

    return jsonify({"mensagem": "Agendamento atualizado!", "agendamento": dados})


# DELETE - remover
@agendamentos_bp.route('/agendamentos/<int:id>', methods=['DELETE'])
def deletar_agendamento(id):
    if id < 0 or id >= len(agendamentos):
        return jsonify({"erro": "Agendamento não encontrado"}), 404

    removido = agendamentos.pop(id)
    salvar_agendamentos()

    return jsonify({"mensagem": "Agendamento removido!", "agendamento": removido})
