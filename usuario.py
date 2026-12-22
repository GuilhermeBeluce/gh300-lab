# função que busca um usuário pelo nome no SQLite
def buscar_usuario(nome):
    import sqlite3

    # Conectar ao banco de dados SQLite
    conn = sqlite3.connect('usuarios.db')
    cursor = conn.cursor()

    # Executar a consulta para buscar o usuário pelo nome
    cursor.execute("SELECT * FROM usuarios WHERE nome = ?", (nome,))
    usuario = cursor.fetchone()

    # Fechar a conexão com o banco de dados
    conn.close()

    return usuario

#teste para protecao de commit na main, pois habilitei o branch protection no repositório

