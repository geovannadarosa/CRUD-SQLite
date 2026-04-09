import sqlite3 as conector

conexao = conector.connect("fabrica543.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS devs(
               id_dev INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR (60),
               area_atuacao VARCHAR (200),
               telefone VARCHAR(14)
               ) """)
# cursor.execute("""INSERT INTO devs (nome, area_atuacao, telefone) VALUES ('Joaozinho', 'Analista de Dados', '67 9999-9999')""")

nomeDev = input('digite o nome do dev:\n')
area = input('digite sua area de atuação do dev:\n')
telefone = input('Digite o número de telefone do dev:\n')

cursor.execute("""INSERT INTO devs (nome, area_atuacao, telefone) VALUES (?,?,?)""", (nomeDev, area, telefone))

cursor.execute(""" SELECT * FROM devs """)
dados = cursor.fetchall()

for desenvolvedores in dados:
    print(desenvolvedores)

conexao.commit()