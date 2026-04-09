import sqlite3 as conector

conexao = conector.connect("fabrica543.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS devs(
               id_dev INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR (60),
               area_atuacao VARCHAR (200),
               telefone VARCHAR(14)
               ) """)

conexao.commit()

def cadastrar():
    nomeDev = input('digite o nome do dev:\n')
    area = input('digite sua area de atuação do dev:\n')
    telefone = input('Digite o número de telefone do dev:\n')

    cursor.execute("""INSERT INTO devs (nome, area_atuacao, telefone) VALUES (?,?,?)""", (nomeDev, area, telefone))
    
    conexao.commit()
    
    print('Cadastro realizado com sucesso!')

def listar():
    cursor.execute(""" SELECT * FROM devs """)
    dados = cursor.fetchall()

    if not dados:
        print("nenhum dev cadastrado.")
        return

    print("\n LISTA DE DEVS")
    for desenvolvedores in dados:
        print(f"ID: {desenvolvedores[0]} | Nome: {desenvolvedores[1]} | Área de atuação: {desenvolvedores[2]} | Telefone: {desenvolvedores[3]}")

def atualizar():
    listar()
    id_dev = int(input('\n digite o id do dev que deseja atualizar:'))

    nomeDev = input('Novo nome:')
    area_atuacao = input('nova área de atuação:')
    tel = input('novo telefone:')

    cursor.execute("""UPDATE devs SET nome = ?, area_atuacao = ?, telefone = ? WHERE id_dev = ?""", (nomeDev, area_atuacao, tel, id_dev))

    conexao.commit()
    print('Dados atualizados com sucesso ❤')

def deletar():
    listar()
    id = int(input('\n digite o id do usuario que deseja deletar:'))

    cursor.execute("""DELETE FROM devs WHERE id_dev = ?""", (id,))
    conexao.commit()

    print("\nusuario deletado com sucesso")

def menu():
    while True:
        print("\n==== MENU ====")
        print("1 - Cadastrar DEV")
        print("2 - Listar DEV")
        print("3 - Atualizar DEV")
        print("4 - Deletar DEV")
        print("5 - Sair")

        op = int(input('digite uma opção listada acima:'))

        match op:
            case 1:
                cadastrar()
            case 2:
                listar()
            case 3:
                atualizar()
            case 4:
                deletar()
            case 5:
                print('tchau ... O bar está aberto...')
                break
            case _:
                print('não sabo o que você digitou...')


menu()

conexao.close()