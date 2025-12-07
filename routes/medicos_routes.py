import os
import json
from flask import Blueprint, request, jsonify

# Caminho do arquivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'medicos.json')

# Funções auxiliares
def carregar_medicos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_medicos():
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(medicos, f, indent=4, ensure_ascii=False)

# Blueprint
medicos_bp = Blueprint('medicos', __name__)

# Lista simulando o banco
medicos = carregar_medicos()

# GERAR PRÓXIMO ID
def gerar_id():
    if not medicos:
        return 1
    return max(m["id"] for m in medicos) + 1

# ------- ROTAS -------

# GET - listar todos
@medicos_bp.route('/medicos', methods=['GET'])
def listar_medicos():
    return jsonify(medicos)

# GET por ID
@medicos_bp.route('/medicos/<int:id>', methods=['GET'])
def buscar_medico(id):
    for m in medicos:
        if m["id"] == id:
            return jsonify(m)
    return jsonify({"erro": "Médico não encontrado"}), 404

# POST - criar médico
@medicos_bp.route('/medicos', methods=['POST'])
def criar_medico():
    dados = request.get_json()

    if not dados or 'nome' not in dados or 'crm' not in dados or 'especialidade' not in dados:
        return jsonify({"erro": "Nome, CRM e especialidade são obrigatórios"}), 400

    # Verificar CRM duplicado
    for m in medicos:
        if m["crm"] == dados["crm"]:
            return jsonify({"erro": "CRM já cadastrado!"}), 400

    novo_medico = {
        "id": gerar_id(),
        "nome": dados["nome"],
        "crm": dados["crm"],
        "especialidade": dados["especialidade"]
    }

    medicos.append(novo_medico)
    salvar_medicos()

    return jsonify({"mensagem": "Médico cadastrado!", "medico": novo_medico}), 201

# PUT - atualizar
@medicos_bp.route('/medicos/<int:id>', methods=['PUT'])
def atualizar_medico(id):
    dados = request.get_json()

    for m in medicos:
        if m["id"] == id:
            # verificar CRM duplicado
            for other in medicos:
                if other["crm"] == dados.get("crm") and other["id"] != id:
                    return jsonify({"erro": "CRM já cadastrado!"}), 400

            m["nome"] = dados.get("nome", m["nome"])
            m["crm"] = dados.get("crm", m["crm"])
            m["especialidade"] = dados.get("especialidade", m["especialidade"])

            salvar_medicos()
            return jsonify({"mensagem": "Médico atualizado!", "medico": m})

    return jsonify({"erro": "Médico não encontrado"}), 404

# DELETE
@medicos_bp.route('/medicos/<int:id>', methods=['DELETE'])
def deletar_medico(id):
    for m in medicos:
        if m["id"] == id:
            medicos.remove(m)
            salvar_medicos()
            return jsonify({"mensagem": "Médico removido!", "medico": m})

    return jsonify({"erro": "Médico não encontrado"}), 404
