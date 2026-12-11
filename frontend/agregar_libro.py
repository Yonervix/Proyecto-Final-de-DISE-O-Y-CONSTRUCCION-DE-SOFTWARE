import tkinter as tk
from tkinter import messagebox

from conexion import agregar


def agregar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Agregar Libro")
    ventana.geometry("500x340")
    ventana.config(bg="white")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Agregar Libro",
        bg="white",
        fg="green",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    tk.Label(
        ventana,
        text="Título:",
        bg="white",
        fg="black",
        font=("Arial", 13, "bold")
    ).pack(pady=(5, 2))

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

    def guardar():
        titulo = txt_titulo.get().strip()
        autor = txt_autor.get().strip()

        if not titulo or not autor:
            messagebox.showwarning(
                "Datos incompletos",
                "Título y autor son obligatorios",
                parent=ventana
            )
            return

        respuesta = agregar("/api/libros", {"titulo": titulo,
                                            "autor": autor})

        if "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"],
                                 parent=ventana)
            return

        messagebox.showinfo("Libro", respuesta.get("mensaje",
                                                   "Libro registrado"),
                            parent=ventana)
        ventana.destroy()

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
