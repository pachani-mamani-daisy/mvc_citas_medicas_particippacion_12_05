from flask import Blueprint, request, redirect, url_for, render_template
from database import db
from models.paciente_model import Paciente
from views.paciente_view import render_pacientes

paciente_bp = Blueprint('paciente', __name__)

@paciente_bp.route('/pacientes')
def index():
    lista = Paciente.query.all()
    return render_pacientes(lista)

@paciente_bp.route('/pacientes/create', methods=['POST'])
def create():
    nuevo = Paciente(
        nombre=request.form['nombre'],
        edad=request.form['edad'],
        direccion=request.form['direccion'],
        telefono=request.form['telefono']
    )
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('paciente.index'))

@paciente_bp.route('/pacientes/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    paciente = Paciente.query.get_or_404(id)
    if request.method == 'POST':
        paciente.nombre = request.form['nombre']
        paciente.edad = request.form['edad']
        paciente.direccion = request.form['direccion']
        paciente.telefono = request.form['telefono']
        db.session.commit()
        return redirect(url_for('paciente.index'))
    return render_template('paciente/edit.html', paciente=paciente)

@paciente_bp.route('/pacientes/delete/<int:id>')
def delete(id):
    paciente = Paciente.query.get_or_404(id)
    db.session.delete(paciente)
    db.session.commit()
    return redirect(url_for('paciente.index'))