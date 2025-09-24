import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import logging

# Carregar variáveis de ambiente
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)

def create_app():
    app = Flask(__name__, 
               static_folder=os.path.join(os.path.dirname(__file__), 'static'),
               template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

    # Configurações
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'travel_planner_secret_key_2024')
    # app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
    # app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Habilitar CORS
    CORS(app)

    # Importar e registrar blueprints
    from routes.travel import travel_bp
    app.register_blueprint(travel_bp)

    # Inicializar banco de dados (comentado para a versão atual, pois a interface não usa DB)
    # from models.trip_plan import db
    # db.init_app(app)
    # with app.app_context():
    #     db.create_all() # Cria as tabelas se não existirem

    return app


