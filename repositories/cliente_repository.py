from database import conectar


def cadastrar_cliente(nome, email, telefone, endereco):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO clientes
            (nome, email, telefone, endereco)
            VALUES (?, ?, ?, ?)
        """, (nome, email, telefone, endereco))

        conexao.commit()

        return cursor.lastrowid

    finally:
        conexao.close()


def listar_clientes():
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM clientes")

        clientes = cursor.fetchall()

        return [dict(cliente) for cliente in clientes]

    finally:
        conexao.close()


def buscar_cliente(id):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT * FROM clientes WHERE id = ?", (id,)
        )

        cliente = cursor.fetchone()

        if cliente is None:
            return None

        return dict(cliente)

    finally:
        conexao.close()


def atualizar_cliente(id, nome, email, telefone, endereco):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE clientes
            SET nome = ?,
                email = ?,
                telefone = ?,
                endereco = ?
            WHERE id = ?
        """, (nome, email, telefone, endereco, id))

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()


def excluir_cliente(id):
    conexao = conectar()

    try:
        cursor = conexao.cursor()

        cursor.execute(
            "DELETE FROM clientes WHERE id = ?", (id,)
        )

        conexao.commit()

        return cursor.rowcount > 0

    finally:
        conexao.close()