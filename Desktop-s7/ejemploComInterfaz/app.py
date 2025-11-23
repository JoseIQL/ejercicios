from flask import Flask, request, jsonify, render_template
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

if __name__ == "__main__":
    app.run(debug=True)
