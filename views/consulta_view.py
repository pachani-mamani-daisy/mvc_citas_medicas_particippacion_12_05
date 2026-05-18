from flask import render_template
def render_consultas(consultas, medicos, pacientes):
    return render_template('consulta/index.html', consultas=consultas, medicos=medicos, pacientes=pacientes)