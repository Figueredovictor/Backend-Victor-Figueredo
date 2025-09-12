from flask import Blueprint, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt
from flask_bcrypt import Bcrypt

from config.db import get_db_connection

import os
from dotenv import load_dotenv

# Cargamos las variables de ent
load_dotenv()

#creamos bp

usuarios_bp = Blueprint('usuarios',__name__)

bcrypt = Bcrypt()

@usuarios_bp.route('/register',methods=['POST'])
def registrar():

    data = request.get_json()


