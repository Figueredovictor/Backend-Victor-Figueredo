from flask import Blueprint, request, jsonify
from config.db import get_db_connection

tareas_bp = Blueprint('tareas', __name__)

@tareas_bp.route('/obtener', methods=['GET'])
def get():
    return jsonify ({"mensaje":"estas son tus tareas"})

@tareas_bp.route('/crear', methods=['POST'])
def crear():

#obtener datos del body

    data = request.get_json()

    descripcion = data.get('descripcion')


    return jsonify({"saludo": f"hola {nombre} {apellido} como estas"})

#crear endpoint usando put

@tareas_bp.route('/modificar/<int:user_id>', methods= ['PUT'])
def modificar(user_id):


    #obtenemos los datos del body
    data= request.get_json()

    nombre = data.get('nombre')
    apellido = data.get('apellido')

    mensaje = f"usuario con id: {user_id} y nombre: {nombre} {apellido}"

    return jsonify({"saludo": mensaje})


    