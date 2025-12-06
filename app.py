from flask import Flask
from routes.pacientes_routes import pacientes_bp
from routes.medicos_routes import medicos_bp
from routes.atendimentos_routes import atendimentos_bp
from routes.internacoes_routes import internacoes_bp



from routes.usuarios_routes import usuarios_bp
from routes.especialidades_routes import especialidades_bp
from routes.consultas_routes import consultas_bp
from routes.prontuarios_routes import prontuarios_bp
from routes.agendamentos_routes import agendamentos_bp
from routes.exames_routes import exames_bp







app = Flask(__name__)

# Rota inicial
@app.route('/')
def home():
    return "API SGHSS funcionando!"

@app.route('/status')
def status():
    return {
        "api": "online",
        "versao": "1.0",
        "modulos": ["pacientes", "medicos", "atendimentos", "usuarios"]
    }


# Registrar as rotas dos pacientes
app.register_blueprint(pacientes_bp)
app.register_blueprint(medicos_bp)
app.register_blueprint(atendimentos_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(especialidades_bp)
app.register_blueprint(consultas_bp)
app.register_blueprint(prontuarios_bp)
app.register_blueprint(agendamentos_bp)
app.register_blueprint(exames_bp)
app.register_blueprint(internacoes_bp)







if __name__ == '__main__':
    app.run(debug=True)
