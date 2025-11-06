import mysql.connector

class MedicosRepository:
    def __init__(self, host, usuario, senha, banco):
        self.host = host
        self.usuario = usuario
        self.senha = senha
        self.banco = banco

    def conectar(self):
        conexao = mysql.connector.connect(
            host=self.host,
            user=self.usuario,
            password=self.senha,
            database=self.banco
        )
        return conexao
    
    def listar(self):
        return [{"id": 1, "nome": "asdf"}]

    def listarPorId(self, id):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM medicos WHERE id = %s", [id])

        registro = cursor.fetchone()
        cursor.close()
        conexao.close()

        return registro
    
    def inserir(self, nome, crm):
        id = 1
        return id
    
    def alterar(self, nome, crm, id):
        conexao = self.conectar()

        cursor = conexao.cursor()

        sql = "UPDATE medicos SET nome=%s, crm=%s WHERE id=%s"
        valores = (nome, crm, id)
        cursor.execute(sql, valores)

        conexao.commit()
        total_afetados = cursor.rowcount
        
        cursor.close()
        conexao.close()

        return total_afetados
    
    def listarComEspecialidades(self):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT m.nome, e.nome FROM medicos m
                JOIN especialidades e
                ON id_especialidade = e.id
        """)

        registros = cursor.fetchall()
        cursor.close()
        conexao.close()

        return registros
        