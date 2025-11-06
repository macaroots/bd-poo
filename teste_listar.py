import mysql.connector

nome = input('Nome: ')

conexao = mysql.connector.connect(
  host="10.1.1.109",
  user="admin",
  password="admin",
  database="BD"
)

cursor = conexao.cursor()

cursor.execute("SELECT * FROM medicos WHERE nome like %s", [f'%{nome}%'])

registros = cursor.fetchall()

print('ID\tNome\tCRM')
for id, nome, crm in registros:
  print(f'{id}\t{nome}\t{crm}')