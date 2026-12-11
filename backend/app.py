from flask import Flask, jsonify, request
from flask_cors import CORS
from database import tablas_db, conexion


app = Flask(__name__)
CORS(app)

tablas_db()


#----------------------------listar libros---------

@app.route("/api/libros", methods=["GET"])
def listar_libros():
    try:
        with conexion() as conex:
            libros = conex.execute("""
            SELECT Id, Titulo, Autor FROM Libro ORDER BY Id
            """).fetchall()

            return jsonify([
                {"Id": libro["Id"], "Titulo": libro["Titulo"],
                 "Autor": libro["Autor"]}
                for libro in libros
            ])
    except Exception:
        app.logger.exception("Error al listar libros")
        return jsonify({"error": "No se pudieron listar los libros"}), 500


#----------------------------registrar libro---------

@app.route("/api/libros", methods=["POST"])
def crear_libro():
    datos = request.get_json(silent=True) or {}
    titulo = str(datos.get("titulo") or "").strip()
    autor = str(datos.get("autor") or "").strip()

    if not titulo or not autor:
        return jsonify({"error": "Título y autor son obligatorios"}), 400

    try:
        with conexion() as conex:
            cursor = conex.execute("""
            INSERT INTO Libro (Titulo, Autor)
            VALUES (?,?)
            """, (titulo, autor))

            return jsonify({"mensaje": "Libro registrado correctamente",
                            "Id": cursor.lastrowid}), 201
    except Exception:
        app.logger.exception("Error al registrar libro")
        return jsonify({"error": "No se pudo registrar el libro"}), 500


#----------------------------actualizar libro---------

@app.route("/api/libros/<int:libro_id>", methods=["PUT"])
def actualizar_libro(libro_id):
    datos = request.get_json(silent=True) or {}
    titulo = str(datos.get("titulo") or "").strip()
    autor = str(datos.get("autor") or "").strip()

    if not titulo or not autor:
        return jsonify({"error": "Título y autor son obligatorios"}), 400

    try:
        with conexion() as conex:
            cursor = conex.execute("""
            UPDATE Libro SET Titulo = ?, Autor = ? WHERE Id = ?
            """, (titulo, autor, libro_id))

            if cursor.rowcount == 0:
                return jsonify({"error": "Libro no encontrado"}), 404

            return jsonify({"mensaje": "Libro actualizado correctamente"}), 200
    except Exception:
        app.logger.exception("Error al actualizar libro")
        return jsonify({"error": "No se pudo actualizar el libro"}), 500


#----------------------------eliminar libro---------

@app.route("/api/libros/<int:libro_id>", methods=["DELETE"])
def eliminar_libro(libro_id):
    try:
        with conexion() as conex:
            cursor = conex.execute("""
            DELETE FROM Libro WHERE Id = ?
            """, (libro_id,))

            if cursor.rowcount == 0:
                return jsonify({"error": "Libro no encontrado"}), 404

            return jsonify({"mensaje": "Libro eliminado correctamente"}), 200
    except Exception:
        app.logger.exception("Error al eliminar libro")
        return jsonify({"error": "No se pudo eliminar el libro"}), 500


@app.route('/', methods=['GET'])
def inicio():
    return jsonify({"mensaje": "Api de LibrOS funciona correctamente"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)
