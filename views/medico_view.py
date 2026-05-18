from flask import render_template
def render_medicos(medicos):
    return render_template('medico/index.html', medicos=medicos)