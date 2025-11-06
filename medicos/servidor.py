from flask import Flask, request, render_template
from medicosRepository import MedicosRepository
# from especialidadesRepository import EspecialidadesRepository

# print(os.environ)
# print(os.environ['host'])
# print(os.environ['user'])
# print(os.environ['password'])
# print(os.environ['database'])
host = 'localhost'
user = 'admin'
password = 'admin'
database = 'medicos'

medicosRepository = MedicosRepository(host, user, password, database)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('form_medicos.html', medico=None)

@app.route('/medicos')
def listar():
    medicos = medicosRepository.listar()
    return medicos

@app.route('/medicos/', methods=['POST'])
def inserir():
    nome = request.form.get('nome')
    crm = request.form.get('crm')
    id = medicosRepository.inserir(nome, crm)
    return str(id)

@app.route('/medicos/<id>')
def listar_por_id(id):
    medico = medicosRepository.listarPorId(id)
    return medico

@app.route('/medicos/edit/<id>')
def form_editar(id):
    medico = medicosRepository.listarPorId(id)
    print(medico)
    return render_template('form_medicos.html', medico=medico)

@app.route('/medicos/<id>', methods=['POST'])
def editar(id):
    nome = request.form.get('nome')
    crm = request.form.get('crm')
    medico = medicosRepository.alterar(nome, crm, id)
    return medico

if __name__ == '__main__':
    app.run(debug=True)