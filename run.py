from flask import Flask, redirect, url_for
from database import db
from controllers.medico_controller import medico_bp
from controllers.paciente_controller import paciente_bp
from controllers.consulta_controller import consulta_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinica.db'
app.config['SECRET_KEY'] = 'clave_secreta_123'

db.init_app(app)

# Registro de Blueprints
app.register_blueprint(medico_bp)
app.register_blueprint(paciente_bp)
app.register_blueprint(consulta_bp)

@app.route('/')
def home():
    return redirect(url_for('medico.index'))

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)