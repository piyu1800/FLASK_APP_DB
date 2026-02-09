import os
from dotenv import load_dotenv


BASE_DIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASE_DIR, '.env'))


USERNAME = os.getenv("DB_USERNAME", "root")
PASSWORD = os.getenv("DB_PASSWORD", "root123")
SERVER = os.getenv("DB_HOST", "localhost")
DATABASE = os.getenv("DB_NAME", 'flask_app_db')


SQLALCHEMY_DATABASE_URL = "mysql+pymysql://{}:{}@{}/{}".format(USERNAME, PASSWORD, SERVER, DATABASE)
SQLALCHEMY_ECHO = os.getenv("SQLALCHEMY_ECHO", False)
SQLALCHEMY_TRACK_MODIFICATIONS = False
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ACCESS_TOKEN_EXPIRES = 1 * 60 * 60

