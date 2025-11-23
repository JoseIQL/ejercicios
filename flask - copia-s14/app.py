from flask import Flask, render_template, session, redirect, url_for, request
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_sqlalchemy import SQLAlchemy
from auth.routes import auth_bp, oauth
from s3Service.s3service import s3_service
from dotenv import load_dotenv
from pysentimiento import create_analyzer
from models import db, Image, Review
import os


load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

app.config["GOOGLE_CLIENT_ID"] = os.getenv("GOOGLE_CLIENT_ID")
app.config["GOOGLE_CLIENT_SECRET"] = os.getenv("GOOGLE_CLIENT_SECRET")
oauth.init_app(app)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reviews.db'  # base de datos local
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
with app.app_context():
    db.create_all()

login_manager = LoginManager(app)
login_manager.login_view = "auth.login"

app.register_blueprint(auth_bp)
app.register_blueprint(s3_service)

class User(UserMixin):
    def __init__(self, id_, name, email):
        self.id = id_
        self.name = name
        self.email = email

@login_manager.user_loader
def load_user(user_id):
    user_data = session.get("user")
    if user_data and user_data["id"] == user_id:
        return User(user_data["id"], user_data["name"], user_data["email"])
    return None


sentiment_analyzer = create_analyzer(task="sentiment", lang="es")  # pysentimiento

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/profile")
@login_required
def profile():
    user_reviews = Review.query.filter_by(user_id=current_user.id).all()
    return render_template("profile.html", user=current_user, reviews=user_reviews)

@app.route("/reviews", methods=["POST"])
@login_required
def add_review():
    text = request.form.get("text")
    if text:
        result = sentiment_analyzer.predict(text)
        label = result.output 
        if label == "POS":
            sentiment = "POSITIVE"
        elif label == "NEG":
            sentiment = "NEGATIVE"
        else:
            sentiment = "Neutral"

        review = Review(user_id=current_user.id, text=text, sentiment=sentiment)
        db.session.add(review)
        db.session.commit()

    return redirect(url_for("profile"))

@app.route("/logout")
@login_required
def logout():
    logout_user()
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
