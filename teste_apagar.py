import mysql.connector

id = int(input('ID: '))

conexao = mysql.connector.connect(
  host="10.1.1.109",
  user="admin",
  password="admin",
  database="BD"
)

cursor = conexao.cursor()

sql = "DELETE FROM medicos WHERE id=%s"
valores = (id,)
cursor.execute(sql, valores)

conexao.commit()

print(cursor.rowcount, "registro apagado.")