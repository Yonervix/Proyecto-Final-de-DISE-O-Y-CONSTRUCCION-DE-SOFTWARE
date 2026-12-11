import json
import urllib.error
import urllib.request

# Direccion donde corre el backend (app.py)
URL = "http://127.0.0.1:5000"


# Funcion interna: hace la peticion a la API
def _solicitar(ruta, metodo="GET", datos=None):
    cuerpo = None
    encabezados = {}

    if datos is not None:
        cuerpo = json.dumps(datos).encode("utf-8")
        encabezados["Content-Type"] = "application/json"

    peticion = urllib.request.Request(URL + ruta, data=cuerpo,
                                      headers=encabezados, method=metodo)

    try:
        with urllib.request.urlopen(peticion) as respuesta:
            return json.loads(respuesta.read())
    except urllib.error.HTTPError as error:
        return json.loads(error.read())
    except urllib.error.URLError:
        return {"error": "No se pudo conectar con el servidor"}


# Traer la lista de libros
def obtener(ruta):
    return _solicitar(ruta, "GET")


# Crear un libro nuevo
def agregar(ruta, datos):
    return _solicitar(ruta, "POST", datos)


# Cambiar un libro existente
def actualizar(ruta, datos):
    return _solicitar(ruta, "PUT", datos)


# Borrar un libro
def eliminar(ruta):
    return _solicitar(ruta, "DELETE")
