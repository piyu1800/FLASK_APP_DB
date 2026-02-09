# Import core libraries
from flask import Flask  # Main Flask framework
from flask_cors import CORS  # Enables Cross-Origin Resource Sharing
from flask_restful import Api  # For creating RESTful APIs
from flask_sqlalchemy import SQLAlchemy  # ORM for SQL databases
from flask_migrate import Migrate  # Handles SQLAlchemy database migrations
from flask_jwt_extended import JWTManager  # Manages JWT (JSON Web Tokens) for authentication
from dotenv import load_dotenv  # Loads environment variables from a .env file
import os  # Standard Python library for OS interactions

# Load environment variables from the .env file (e.g., DB credentials, secrets)
load_dotenv()

# Initialize the Flask application
app = Flask(__name__)

# Load configuration settings from a separate config.py file
app.config.from_object("config")

# Create an API instance using Flask-RESTful to register resource-based routes
api = Api(app)

# Set up the SQLAlchemy database URI using environment variables (MySQL + PyMySQL)
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{os.getenv('DB_USERNAME')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST', 'localhost')}/{os.getenv('DB_NAME')}"

# Disable modification tracking to save memory (optional but recommended)
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable CORS to allow frontend apps (on different domains/ports) to make API requests
CORS(app)

# Initialize the SQLAlchemy ORM with the Flask app
db = SQLAlchemy(app)

# Initialize JWT manager for handling login sessions via tokens
jwt = JWTManager(app)

# Initialize Flask-Migrate for handling migrations (like creating or updating tables)
migrate = Migrate(app, db)

# Import route definitions after initializing `api` to avoid circular imports
from flask_app import routes
