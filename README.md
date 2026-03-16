# Flask RPG API 🗡️

Una API RESTful construida con Python y Flask para gestionar un gremio de aventureros. Este proyecto demuestra la implementación de Programación Orientada a Objetos (POO), el patrón de diseño Singleton para persistencia en memoria, y seguridad básica mediante tokens.

## 🚀 Características
* Arquitectura RESTful con `Flask-RESTful`.
* Ciclo CRUD completo (Crear, Leer, Actualizar, Eliminar).
* Autenticación básica mediante cabeceras HTTP (`Authorization: Bearer`).
* Base de datos en memoria (Tabla Hash/Diccionario) usando el patrón Singleton.
* Manejo estricto de errores HTTP (400, 403, 404, 500).

## 🛠️ Instalación y Configuración

1. Clona el repositorio:
   ```bash
   git clone git@github.com:SebasBB1727/API_Restful_rpg_POO
   cd API_Restful_rpg_POO
   
2. Crea y activa tu entorno virtual
    ```bash
   python -m venv venv 
* En Windows: venv\Scripts\activate
* En Mac/Linux: source venv/bin/activate

3. Instala las dependencias
    ````bash
    pip install flask flask-restful

4. Ejecuta el servidor
    ```bash
   python app.py
## Endpoints de la API
| Metodo |       Endpoint        |       Descripcion       |                Body (JSON)/Headers                |
|:------:|:---------------------:|:-----------------------:|:-------------------------------------------------:|
|  GET   |     /aventureros      | Obtiene todo el gremio  |                        n/a                        |
|  POST  |     /aventureros      |    Crea un personaje    |     {"nombre": "Arthur", "tipo": "Guerrero"}      |
|  GET   | /aventureros/<nombre> |  Obtiene un personaje.  |                        n/a                        |
|  PUT   | /aventureros/<nombre> | Actualiza estadísticas. |           {"vida": 200, "arma": "Arco"}           |
| DELETE |     /aventureros      |  Borra todo el gremio.  | Header: Authorization: Bearer 12345_token_secreto |
