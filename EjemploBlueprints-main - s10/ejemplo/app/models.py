from . import db

class Evento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    secciones = db.relationship("Seccion", backref="evento", cascade="all, delete")

class Seccion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    hora_inicio = db.Column(db.String(10))
    hora_fin = db.Column(db.String(10))
    evento_id = db.Column(db.Integer, db.ForeignKey("evento.id"), nullable=False)
