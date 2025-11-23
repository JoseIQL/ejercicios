from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Image(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    url = db.Column(db.String(500), nullable=False)
    description = db.Column(db.String(250))
    section = db.Column(db.String(50), nullable=False)
    user_id = db.Column(db.String(100))
    user_name = db.Column(db.String(150))  

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(100))
    text = db.Column(db.String(500))
    sentiment = db.Column(db.String(20)) 
