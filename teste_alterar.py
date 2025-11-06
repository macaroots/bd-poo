import mysql.connector

id = int(input('ID: '))
nome = input('Nome: ')
crm = int(input('CRM: '))

conexao = mysql.connector.connect(
  host="10.1.1.109",
  user="admin",
  password="admin",
  database="BD"
)

cursor = conexao.cursor()

sql = "UPDATE medicos SET nome=%s, crm=%s WHERE id=%s"
valores = (nome, crm, id)
cursor.execute(sql, valores)

conexao.commit()

print(cursor.rowcount, "registro alterado.")