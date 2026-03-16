from functools import wraps
from flask import request, Flask
from flask_restful import Resource, Api
from models import Guerrero, Mago
from database import BaseDatosMemoria

app = Flask(__name__)
api = Api(app)
#Decorador con metodo profesional
def require_token(funcion_original):
    #utilizamos wrap para no modificar el valor interno de mi funcion original y no se rompa
    #al querer utilizar mi decorador
    @wraps(funcion_original)
    #con *arg y **Kwargs le estamos asegurando a mi funcion pasarle todos los datos necesarios
    #para que la funcion original pueda ejecutarse sin problemas
    def funcion(*args, **kwargs):
        #Utilizamos un metodo de autenticación utilizado en la industria para verificar que la solicitud
        #posea las credenciales necesarias para acceder
        if request.headers.get("Authorization") == "Bearer 12345_token_secreto":
            return funcion_original(*args, **kwargs)
        else:
            #utilzamos la respuesta en diccionario para que flask lo pueda leer e interpretarlo como un
            #archivo json y le decimos al servidor que está bien, pero no puede acceder a esa solicitud
            return {"mensaje": "Acceso Denegado"}, 403
    return funcion

class GestorAventureros(Resource):
    def get(self):
        db = BaseDatosMemoria()
        return db.aventureros

    def post(self):
        data = request.get_json()
        #Para que funcione tienen que enviar una peticion en forma de diccionario (json) similar a
        #{"nombre":"Legolas","tipo":"Guerrero"} o sea un tipo de las clases previamente definidas
        if data["tipo"]=="Guerrero":
            nuevo_personaje = Guerrero(data["nombre"])
        elif data["tipo"]=="Mago":
            nuevo_personaje = Mago(data["nombre"])
        else:
            return {"mensaje": "Tipo de clase no valida"}, 400

        db = BaseDatosMemoria()
        db.aventureros[data["nombre"]] = nuevo_personaje.traductor()
        return {"mensaje" : f"Aventurero {data['nombre']} creado exitosamente"}, 201

    @require_token
    def delete(self):
        db = BaseDatosMemoria()
        db.aventureros.clear()
        return {"mensaje":"Todos los aventureros han sido eliminados"}, 200

class AventureroUnico(Resource):
    def get(self,nombre):
        db = BaseDatosMemoria()
        personaje = db.aventureros.get(nombre)
        if personaje:
            return personaje,200
        else:
            return {"mensaje": f"El personaje {nombre} no fue encontrado"}, 404

    def put(self,nombre):
        db = BaseDatosMemoria()
        personaje = db.aventureros.get(nombre)
        if not personaje:
            return {"mensaje": f"El personaje {nombre} no fue encontrado"}, 400

        data = request.get_json()

        if not data:
            return {"mensaje":"No se recibieron datos para actualizar"},400

        llave_permitida = {"vida","danio", "arma"}
        for llave_recibida in data.keys():
            if llave_recibida not in llave_permitida:
                return {"mensaje": f"El valor {llave_recibida} no puede modificarse"
                                   f" o no es un parametro valido"},400
        if "vida" in data:
            personaje["vida"] = data["vida"]
        if "danio" in data:
            personaje["danio"] = data["danio"]
        if "arma" in data:
            personaje["arma"] = data["arma"]

        return {"mensaje": f"Los datos de {nombre} han sido actualizados con exito",
                "nuevos datos" : personaje}, 200


api.add_resource(GestorAventureros, '/aventureros')
api.add_resource(AventureroUnico, '/aventureros/<string:nombre>')

if __name__ == '__main__':
    print("Iniciando el servidor local en el puerto 5000...")
    app.run(debug=True, port=5000)