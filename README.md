SGHSS – Sistema de Gerenciamento Hospitalar Simples

API desenvolvida em Python + Flask para gerenciar informações hospitalares como pacientes, médicos, atendimentos, consultas, exames e internações.

O projeto utiliza arquivos JSON para simular um banco de dados, sem necessidade de servidor SQL.

🏗 Tecnologias Utilizadas

Python 3

Flask

JSON (simulação de banco)

Postman (para testes da API)

📂 Estrutura do Projeto
sghss_backend/
│
├── app.py
├── pacientes.json
├── medicos.json
├── atendimentos.json
├── exames.json
├── internacoes.json
│
└── routes/
    ├── pacientes_routes.py
    ├── medicos_routes.py
    ├── atendimentos_routes.py
    ├── exames_routes.py
    └── internacoes_routes.py

🚀 Como Executar o Projeto
1️⃣ Ativar ambiente virtual
venv\Scripts\activate

2️⃣ Iniciar o servidor
python app.py

3️⃣ Acessar no navegador
http://127.0.0.1:5000

📚 Endpoints da API
🧑‍⚕️ Pacientes
Ação	Método	Rota
Listar todos	GET	/pacientes
Buscar por ID	GET	/pacientes/<id>
Criar	POST	/pacientes
Atualizar	PUT	/pacientes/<id>
Deletar	DELETE	/pacientes/<id>

Exemplo POST

{
  "nome": "Maria",
  "cpf": "12345678900"
}

🩺 Médicos
Ação	Método	Rota
GET	/medicos	
GET por ID	/medicos/<id>	
POST	/medicos	
PUT	/medicos/<id>	
DELETE	/medicos/<id>	
📝 Atendimentos
Método	Rota
GET	/atendimentos
GET por ID	/atendimentos/<id>
POST	/atendimentos
PUT	/atendimentos/<id>
DELETE	/atendimentos/<id>
🧪 Exames

Mesma estrutura:

GET /exames
GET /exames/<id>
POST /exames
PUT /exames/<id>
DELETE /exames/<id>

🏥 Internações
GET /internacoes
GET /internacoes/<id>
POST /internacoes
PUT /internacoes/<id>
DELETE /internacoes/<id>

🔐 Login
POST /login


Exemplo

{
  "usuario": "admin",
  "senha": "1234"
}

📌 Autor

Felipe
Projeto: Desenvolvimento Back-end – SGHSS