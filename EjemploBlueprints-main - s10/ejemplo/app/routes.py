from flask import Blueprint, render_template

from flask import Blueprint, render_template, request, redirect, url_for
from .models import db, Evento, Seccion

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")


bp = Blueprint("routes", __name__)

@bp.route("/eventos")
def listar_eventos():
    eventos = Evento.query.all()
    return render_template("eventos.html", eventos=eventos)

@bp.route("/crear_evento", methods=["GET", "POST"])
def crear_evento():
    if request.method == "POST":
        nombre = request.form["nombre"]
        descripcion = request.form["descripcion"]
        nuevo = Evento(nombre=nombre, descripcion=descripcion)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for("routes.listar_eventos"))
    return render_template("crear_evento.html")

@bp.route("/evento/<int:evento_id>")
def ver_evento(evento_id):
    evento = Evento.query.get_or_404(evento_id)
    return render_template("ver_evento.html", evento=evento)

@bp.route("/evento/<int:evento_id>/nueva_seccion", methods=["GET", "POST"])
def nueva_seccion(evento_id):
    evento = Evento.query.get_or_404(evento_id)
    if request.method == "POST":
        titulo = request.form["titulo"]
        hora_inicio = request.form["hora_inicio"]
        hora_fin = request.form["hora_fin"]
        nueva = Seccion(titulo=titulo, hora_inicio=hora_inicio, hora_fin=hora_fin, evento=evento)
        db.session.add(nueva)
        db.session.commit()
        return redirect(url_for("routes.ver_evento", evento_id=evento.id))
    return render_template("nueva_seccion.html", evento=evento)
