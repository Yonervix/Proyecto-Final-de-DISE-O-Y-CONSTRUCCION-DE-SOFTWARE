import tkinter as tk
from tkinter import messagebox

from conexion import obtener, actualizar


def editar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Editar Libro")
    ventana.geometry("620x540")
    ventana.config(bg="white")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Editar Libro",
        bg="white",
        fg="green",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    tk.Label(
        ventana,
        text="Seleccione un libro de la lista:",
        bg="white",
        fg="black",
        font=("Arial", 11)
    ).pack(pady=(0, 5))

    # Lista donde se muestran los libros (Id | Titulo | Autor)
    lista = tk.Listbox(ventana, font=("Courier", 11), height=8)
    lista.pack(padx=20, fill="x")

    # Aqui se guardan los libros que llegan de la API
    libros = []

    # Id del libro que se esta editando (None si no hay seleccion)
    libro_actual = {"id": None}

    tk.Label(
        ventana,
        text="Título:",
        bg="white",
        fg="black",
        font=("Arial", 13, "bold")
    ).pack(pady=(10, 2))

    txt_titulo = tk.Entry(ventana, width=40, font=("Arial", 13))
    txt_titulo.pack(pady=5)

    tk.Label(
        ventana,
        text="Autor:",
        bg="white",
        fg="black",
        font=("Arial", 13, "bold")
    ).pack(pady=(5, 2))

    txt_autor = tk.Entry(ventana, width=40, font=("Arial", 13))
    txt_autor.pack(pady=5)

    def cargar():
        # Pedir los libros al backend
        respuesta = obtener("/api/libros")

        libros.clear()
        lista.delete(0, tk.END)

        if isinstance(respuesta, dict) and "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        # Mostrar cada libro en la lista
        for libro in respuesta:
            libros.append(libro)
            lista.insert(
                tk.END,
                str(libro["Id"]) + " | " + libro["Titulo"] + " | " + libro["Autor"]
            )

    def seleccionar(evento):
        # Saber que libro se selecciono en la lista
        seleccion = lista.curselection()

        if not seleccion:
            return

        libro = libros[seleccion[0]]
        libro_actual["id"] = libro["Id"]

        # Poner los datos del libro en las cajas de texto
        txt_titulo.delete(0, tk.END)
        txt_titulo.insert(0, libro["Titulo"])
        txt_autor.delete(0, tk.END)
        txt_autor.insert(0, libro["Autor"])

    lista.bind("<<ListboxSelect>>", seleccionar)

    def guardar():
        if libro_actual["id"] is None:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un libro de la lista",
                parent=ventana
            )
            return

        titulo = txt_titulo.get().strip()
        autor = txt_autor.get().strip()

        if not titulo or not autor:
            messagebox.showwarning(
                "Datos incompletos",
                "Título y autor son obligatorios",
                parent=ventana
            )
            return

        respuesta = actualizar(
            "/api/libros/" + str(libro_actual["id"]),
            {"titulo": titulo, "autor": autor}
        )

        if isinstance(respuesta, dict) and "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        messagebox.showinfo(
            "Libro",
            respuesta.get("mensaje", "Libro actualizado"),
            parent=ventana
        )

        # Refrescar la lista con los datos nuevos
        cargar()

    botones = tk.Frame(ventana, bg="white")
    botones.pack(pady=15)

    tk.Button(
        botones,
        text="Guardar",
        command=guardar,
        bg="white",
        fg="green",
        font=("Arial", 12, "bold"),
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Salir",
        command=ventana.destroy,
        bg="white",
        fg="red",
        font=("Arial", 12, "bold"),
        width=12
    ).pack(side="left", padx=5)

    # Cargar la lista al abrir la ventana
    cargar()
