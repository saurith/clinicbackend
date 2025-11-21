#1) Importar librerias
from flask import Blueprint, request, jsonify
import utils.db as db

#2) Crear el blueprint para usuarios
user = Blueprint("user",__name__)

#CRUD de la tabla usuario
#3) C = Create Metodo para crear un nuevo usuario
@user.route('/user', methods=['POST'])
def create():
    try:
        data = request.get_json()
        conn = db.conexion()
        cursor = conn.cursor()
        sql = "INSERT INTO user (name, email,phone,password) VALUES (%s, %s,%s,%s)"
        cursor.execute(sql,(data['name'], 
                            data['email'], 
                            data['phone'], 
                            data['password']))
        conn.commit()
        
        return {"message":"Usuario creado correctamente"}, 201
    except Exception as e:
        return {"error": str(e)}, 500

#4) R = Read Definir ruta para obtener todos los usuarios
@user.route('/user', methods=['GET'])
def read():
    try:
        conn = db.conexion()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM user")
        return cursor.fetchall()
    except Exception as e:
        return {"error": str(e)}, 500   
    
#5) U = Update Metodo para actualizar un usuario
@user.route('/user/<int:id>', methods=['PUT'])
def update(id):
    try:
        conn = db.conexion()
        cursor = conn.cursor()
        data = request.get_json()
        sql = "UPDATE user SET name = %s, email = %s, phone = %s WHERE id = %s"
        cursor.execute(sql,(data['name'], 
                            data['email'], 
                            data['phone'], 
                            id))
        conn.commit()
        return {"message":"Usuario actualizado correctamente"}, 200

    except Exception as e:
        return {"error": str(e)},500
    
#6) D = Delete Metodo para eliminar un usuario
@user.route('/user/<int:id>', methods=['DELETE'])
def detele(id):
    try:
        conn = db.conexion()
        cursor = conn.cursor()
        sql = "DELETE FROM user WHERE id= %s"
        cursor.execute(sql,(id,))
        conn.commit()
        return {"message":"Usuario eliminado correctamente"}, 200
    except Exception as e:
        return {"error": str(e)},500 
