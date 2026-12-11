# LibrOS

Sistema de biblioteca simple para gestionar libros (CRUD).

- **Backend:** Flask + SQLite
- **Frontend:** Tkinter (escritorio)
- **Campos de un libro:** Título y Autor

## Pantallas

1. **Menú principal:** Agregar Libro, Editar Libro, Eliminar Libro, Salir.
2. **Agregar Libro:** formulario con Título y Autor.
3. **Editar Libro:** lista de libros, seleccionas uno y guardas los cambios.
4. **Eliminar Libro:** lista de libros, seleccionas uno y confirmas la eliminación.

## Estructura del proyecto

```
libreria/
├── backend/
│   ├── app.py             # API Flask (CRUD)
│   ├── database.py        # Conexión y creación de la tabla Libro
│   ├── requirements.txt
│   └── libreria.db        # Base de datos (se crea automáticamente)
└── frontend/
    ├── main.py            # Menú principal
    ├── conexion.py        # Funciones que llaman a la API
    ├── agregar_libro.py
    ├── editar_libro.py
    └── eliminar_libro.py
```

## Requisitos

- Python 3.10 o superior
- Tkinter (incluido con Python en Windows)
- Flask y Flask-Cors (ver `backend/requirements.txt`)

## Instalación

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Cómo ejecutarlo

Se necesitan **dos terminales**.

**Terminal 1 — Backend (primero):**

```bash
cd backend
venv\Scripts\python.exe app.py
```

El servidor queda disponible en `http://127.0.0.1:5000`.

**Terminal 2 — Frontend:**

```bash
cd frontend
python main.py
```

## API

| Método | Ruta | Acción |
|---|---|---|
| GET | `/api/libros` | Listar libros |
| POST | `/api/libros` | Crear libro |
| PUT | `/api/libros/<id>` | Actualizar libro |
| DELETE | `/api/libros/<id>` | Eliminar libro |

Ejemplo del cuerpo para crear o actualizar:

```json
{
  "titulo": "Cien años de soledad",
  "autor": "Gabriel García Márquez"
}
```

Título y Autor son obligatorios. Si faltan, la API responde con `400`.
