from flask import Blueprint, request, redirect, url_for
from database import db
from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from views.consulta_view import render_consultas

consulta_bp = Blueprint('consulta', __name__)

@consulta_bp.route('/consultas')
def index():
    # REQUERIMIENTO EXTRA: Filtro por fecha
    fecha_filtro = request.args.get('fecha_filtro')
    if fecha_filtro:
        lista = Consulta.query.filter_by(fecha=fecha_filtro).all()
    else:
        lista = Consulta.query.all()
    
    return render_consultas(lista, Medico.query.all(), Paciente.query.all())

@consulta_bp.route('/consultas/create', methods=['POST'])
def create():
    nueva = Consulta(
        fecha=request.form['fecha'],
        diagnostico=request.form['diagnostico'],
        tratamiento=request.form['tratamiento'],
        id_medico=request.form['id_medico'],
        id_paciente=request.form['id_paciente']
    )
    db.session.add(nueva); db.session.commit()
    return redirect(url_for('consulta.index'))