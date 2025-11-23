from flask import Blueprint, render_template

event_bp = Blueprint("event", __name__)

@event_bp.route("/")
def overview():
    # ruta: /event/
    return render_template("event.html")
