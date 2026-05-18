from flask import Blueprint, request, redirect, url_for, render_template
from database import db
from models.medico_model import Medico
from views.medico_view import render_medicos

medico_bp = Blueprint('medico', __name__)

@medico_bp.route('/medicos')
def index():
    lista = Medico.query.all()
    return render_medicos(lista)

@medico_bp.route('/medicos/create', methods=['POST'])
def create():
    nuevo = Medico(
        nombre=request.form['nombre'],
        especialidad=request.form['especialidad'],
        telefono=request.form['telefono'],
        correo=request.form['correo']
    )
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('medico.index'))

# RUTA PARA EDITAR
@medico_bp.route('/medicos/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    medico = Medico.query.get_or_404(id)
    if request.method == 'POST':
        medico.nombre = request.form['nombre']
        medico.especialidad = request.form['especialidad']
        medico.telefono = request.form['telefono']
        medico.correo = request.form['correo']
        db.session.commit()
        return redirect(url_for('medico.index'))
    return render_template('medico/edit.html', medico=medico)

# RUTA PARA ELIMINAR
@medico_bp.route('/medicos/delete/<int:id>')
def delete(id):
    medico = Medico.query.get_or_404(id)
    db.session.delete(medico)
    db.session.commit()
    return redirect(url_for('medico.index'))