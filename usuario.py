from flask import Flask, request

app = Flask(__name__)

@app.get("/usuario")
def consultar_usuario() -> str:
    """Busca um usuário informado na requisição."""
    nome = request.args["nome"]
    buscar_usuario(nome)
    return "Busca concluída"


# função que busca um usuário pelo nome no SQLite
def buscar_usuario(nome):
    import sqlite3

    # Conectar ao banco de dados SQLite
    conn = sqlite3.connect('usuarios.db')
    try:
        cursor = conn.cursor()

        # Executar a consulta para buscar o usuário pelo nome
        cursor.execute("SELECT * FROM usuarios WHERE nome = ?" , (nome,)) 
        usuario = cursor.fetchone()

        return usuario
    finally:
        # Fechar a conexão com o banco de dados
        conn.close()

#testar auto PR com as credenciais corretas e permissoes