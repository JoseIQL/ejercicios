from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config.from_object('config.Config')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///eventos.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.secret_key = 'clave_super_secreta'

    # Inicializar base de datos con la app
    db.init_app(app)

    # Importar y registrar blueprints
    from .routes import main
    from .event import event_bp
    from .routes import bp as routes_bp

    app.register_blueprint(main)
    app.register_blueprint(event_bp, url_prefix="/event")
    app.register_blueprint(routes_bp)

    return app
