import sqlite3

def dml_ddl(query, params=None): # CREATE/ALTER/DROP TABLE | UPDATE/INSERT/DELETE
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)
    conn.commit()
    conn.close()

def dql(query): # SELECT
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()  
    print(result)
    conn.close()
    return result

if __name__ == "__main__":
    query_create = """
        CREATE TABLE IF NOT EXISTS livros (
        id INTEGER PRiMARY KEY AUTOINCREMENT,
        isbn TEXT,
        titulo TEXT,
        autor TEXT,
        genero TEXT,
        ano_publicacao INTEGER,
        editora TEXT,
        paginas INT,
        status TEXT,
        localizacao TEXT
        );
        """
    
    # dml_ddl(query_create)
    # print("Tabela criada com sucesso!")

    # query_insert = """
    # INSERT INTO livros (isbn, titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao) 
    # VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
    # """

    # dados_livro1 = (1233421, "bruh", "o", "jorge", "é", "bonito", "enois", "temnomenfiote", "colefiote")
    # dados_livro = ('978-85', 'O Hobbit', 'J.R.R. Tolkien', 'Fantasia', 1937, 'HarperCollins', 336, 'Disponível', 'Estante A1')
    # dml_ddl(query_insert, dados_livro1)
    # dml_ddl(query_insert, dados_livro)
    # print("Tentativa de inserção concluída.")

    # query_update = """
    # UPDATE livros
    # SET status = ?
    # WHERE id = ?;
    # """

    # novos_dados = ("feminino_do_sapo(perereca)", 1)
    # dml_ddl(query_update, novos_dados)
    # print("Tentativa de update concluída.")

    query_delete = """
    DELETE FROM livros
    WHERE id = ?;
    """

    dml_ddl(query_delete, (2,))
    print("Tentativa de exclusão concluída.")
    
    