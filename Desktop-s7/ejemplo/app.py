from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "email": self.email}

with app.app_context():
    db.create_all()

@app.route("/api/users", methods=["GET"])
def api_get_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@app.route("/api/users", methods=["POST"])
def api_create_user():
    data = request.get_json()
    new_user = User(nombre=data["nombre"], email=data["email"])
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.to_dict()), 201

@app.route("/api/users/<int:id>", methods=["PUT"])
def api_update_user(id):
    user = User.query.get_or_404(id)
    data = request.get_json()
    user.nombre = data.get("nombre", user.nombre)
    user.email = data.get("email", user.email)
    db.session.commit()
    return jsonify(user.to_dict())

@app.route("/api/users/<int:id>", methods=["DELETE"])
def api_delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "Usuario eliminado"}), 200

@app.route("/users")
def users_template():
    users = User.query.all()
    return render_template("users.html", users=users)

@app.route("/users/new", methods=["GET", "POST"])
def new_user_form():
    if request.method == "POST":
        nombre = request.form["nombre"]
        email = request.form["email"]
        new_user = User(nombre=nombre, email=email)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for("users_template"))
    return render_template("new_user.html")

@app.route("/users/edit/<int:id>", methods=["GET", "POST"])
def edit_user_form(id):
    user = User.query.get_or_404(id)
    if request.method == "POST":
        user.nombre = request.form["nombre"]
        user.email = request.form["email"]
        db.session.commit()
        return redirect(url_for("users_template"))
    return render_template("edit_user.html", user=user)

@app.route("/users/delete/<int:id>", methods=["POST"])
def delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for("users_template"))

if __name__ == "__main__":
    app.run(debug=True)
