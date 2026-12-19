# Repositório de TFCs
Sistema de Gestão de Trabalhos de Fim de Curso.

# Tecnologias
**Backend:** Django + Django Rest Framework
**Fronted:** Vue + Vite
**Base de dados:** SQLite

## Como correr o projecto
Na raiz do projecto: python -m venv venv
Linux: source venv/bin/activate // Windows: venv\Scripts\activate
pip install -r requirements.txt
cd backend
python manage.py migrate
python manage.py makemigrations

Em caso de de usar o django form ou django admin, crie o superuser:
python manage.py createsuperuser

python manage.py runserver
Backend a correr em http://127.0.0.1:8000

Frontedn(Vue)
cd frontend
npm install
npm run dev
Frontend a rodar em http://localhost:5173

# Estrutura do projecto
achados_perdidos/
    backend/    # Django API
    frontend/   # Vue + vite
    README.md
