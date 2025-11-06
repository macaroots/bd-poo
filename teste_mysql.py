import mysql.connector

nome = input('Nome: ')
crm = int(input('CRM: '))

conexao = mysql.connector.connect(
  host="10.1.1.109",
  user="admin",
  password="admin",
  database="BD"
)

cursor = conexao.cursor()

sql = "INSERT INTO medicos (nome, crm) VALUES (%s, %s)"
valores = (nome, crm)
print(sql)
cursor.execute(sql, valores)

conexao.commit()

print(cursor.rowcount, "record inserted.")
print(f'Inserido novo registro #{cursor.lastrowid}')