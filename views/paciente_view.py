from flask import render_template
def render_pacientes(pacientes):
    return render_template('paciente/index.html', pacientes=pacientes)