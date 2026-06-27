from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Date, Time

from core.config import get_settings

settings = get_settings()

app_flask = Flask(__name__)
app_flask.config["SQLALCHEMY_DATABASE_URI"] = settings.sqlalchemy_database_uri
app_flask.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app_flask)


class booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    date = db.Column(Date, nullable=False)
    time = db.Column(Time, nullable=False)


def init_db() -> None:
    with app_flask.app_context():
        db.create_all()
