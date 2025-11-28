from flask import Flask
from src.routes import main_bp
import os

def create_app():
    # Adjust template and static folders to be relative to this file
    # src/app.py -> ../templates
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app.secret_key = os.environ.get('SECRET_KEY', 'dev_key')
    
    app.register_blueprint(main_bp)
    
    return app
