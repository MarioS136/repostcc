from django.contrib.auth.hashers import make_password

# BASE SIMULADA DA INSTITUIÇÃO
ESTUDANTES_INSTITUCIONAIS = [
    {
        "id": 1,
        "numero_estudante": "220695",
        "nome": "João Pedro",
        "curso": "Informática",
        "bi_hash": make_password("123")
    },
    {
        "id": 2,
        "numero_estudante": "220694",
        "nome": "Maria Silva",
        "curso": "Gestão",
        "bi_hash": make_password("1234")
    },
    {
        "id": 3,
        "numero_estudante": "220696",
        "nome": "Carlos Alberto",
        "curso": "Informática",
        "bi_hash": make_password("12345")
    },
    {
        "id": 4,
        "numero_estudante": "220697",
        "nome": "Ana Paulo",
        "curso": "Contabilidade",
        "bi_hash": make_password("123456")
    }
]