from flask import Flask
from flask_login import LoginManager
import os

from database.db_session import create_session, init_database
from database.classes import User


app = Flask(__name__)
app.secret_key = 'secret_key'
login_manager = LoginManager()
login_manager.init_app(app)
os.makedirs('base/db', exist_ok=True)  #  Здесть надо будет поменять путь к бд
init_database()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'templates')
app.template_folder = TEMPLATE_DIR


@login_manager.user_loader
def load_user(user_id):
    session = create_session()
    user = session.get(User, user_id)
    session.close()
    return user