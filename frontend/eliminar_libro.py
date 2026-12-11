import tkinter as tk
from tkinter import messagebox

from conexion import obtener, eliminar


def eliminar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Eliminar Libro")
    ventana.geometry("620x470")
    ventana.config(bg="white")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Eliminar Libro",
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
    lista = tk.Listbox(ventana, font=("Courier", 11), height=12)
    lista.pack(padx=20, pady=5, fill="both", expand=True)

    # Aqui se guardan los libros que llegan de la API
    libros = []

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

    def borrar():
        # Saber que libro se selecciono en la lista
        seleccion = lista.curselection()

        if not seleccion:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un libro de la lista",
                parent=ventana
            )
            return

        libro = libros[seleccion[0]]

        # Pedir confirmacion antes de eliminar
        confirmar = messagebox.askyesno(
            "Eliminar",
            "¿Eliminar el libro '" + libro["Titulo"] + "'?",
            parent=ventana
        )

        if not confirmar:
            return

        respuesta = eliminar("/api/libros/" + str(libro["Id"]))

        if isinstance(respuesta, dict) and "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        messagebox.showinfo(
            "Libro",
            respuesta.get("mensaje", "Libro eliminado"),
            parent=ventana
        )

        # Refrescar la lista sin el libro eliminado
        cargar()

    botones = tk.Frame(ventana, bg="white")
    botones.pack(pady=15)

    tk.Button(
        botones,
        text="Eliminar",
        command=borrar,
        bg="white",
        fg="red",
        font=("Arial", 12, "bold"),
        width=12
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Salir",
        command=ventana.destroy,
        bg="white",
        fg="black",
        font=("Arial", 12, "bold"),
        width=12
    ).pack(side="left", padx=5)

    # Cargar la lista al abrir la ventana
    cargar()
