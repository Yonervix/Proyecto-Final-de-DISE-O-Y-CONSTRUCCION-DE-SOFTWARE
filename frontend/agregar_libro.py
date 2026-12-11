import tkinter as tk
from tkinter import messagebox

from conexion import agregar


def agregar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Agregar Libro")
    ventana.geometry("520x360")
    ventana.config(bg="#F6F8F7")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Agregar libro",
        bg="#F6F8F7",
        fg="#1E6F5C",
        font=("Segoe UI", 20, "bold")
    ).pack(pady=(18, 6))

    tk.Label(
        ventana,
        text="Completa los datos y pulsa Guardar. Puedes agregar varios libros seguidos.",
        bg="#F6F8F7",
        fg="#4B5563",
        font=("Segoe UI", 10)
    ).pack(pady=(0, 12))

    formulario = tk.Frame(ventana, bg="#F6F8F7")
    formulario.pack(padx=30, fill="x")

    tk.Label(
        formulario,
        text="Titulo:",
        bg="#F6F8F7",
        fg="#1F2937",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w", pady=(6, 2))

    txt_titulo = tk.Entry(
        formulario,
        width=40,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )
    txt_titulo.pack(fill="x", ipady=4)

    tk.Label(
        formulario,
        text="Autor:",
        bg="#F6F8F7",
        fg="#1F2937",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w", pady=(10, 2))

    txt_autor = tk.Entry(
        formulario,
        width=40,
        font=("Segoe UI", 12),
        bd=1,
        relief="solid"
    )
    txt_autor.pack(fill="x", ipady=4)

    def guardar():
        titulo = txt_titulo.get().strip()
        autor = txt_autor.get().strip()

        if not titulo or not autor:
            messagebox.showwarning(
                "Datos incompletos",
                "Titulo y autor son obligatorios.",
                parent=ventana
            )
            return

        respuesta = agregar("/api/libros", {"titulo": titulo, "autor": autor})

        if "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        messagebox.showinfo(
            "Libro guardado",
            respuesta.get("mensaje", "Libro registrado correctamente."),
            parent=ventana
        )

        # Limpiar campos para poder agregar otro libro sin cerrar la ventana
        txt_titulo.delete(0, tk.END)
        txt_autor.delete(0, tk.END)
        txt_titulo.focus_set()

    botones = tk.Frame(ventana, bg="#F6F8F7")
    botones.pack(pady=20)

    tk.Button(
        botones,
        text="Guardar",
        command=guardar,
        bg="#1E6F5C",
        fg="white",
        activebackground="#195C4D",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        width=12,
        bd=0,
        pady=6,
        cursor="hand2"
    ).pack(side="left", padx=6)

    tk.Button(
        botones,
        text="Limpiar",
        command=lambda: (txt_titulo.delete(0, tk.END), txt_autor.delete(0, tk.END), txt_titulo.focus_set()),
        bg="white",
        fg="#1F2937",
        activebackground="#F0F0F0",
        font=("Segoe UI", 11),
        width=10,
        bd=1,
        relief="solid",
        pady=5,
        cursor="hand2"
    ).pack(side="left", padx=6)

    tk.Button(
        botones,
        text="Cerrar",
        command=ventana.destroy,
        bg="white",
        fg="#1F2937",
        activebackground="#F0F0F0",
        font=("Segoe UI", 11),
        width=10,
        bd=1,
        relief="solid",
        pady=5,
        cursor="hand2"
    ).pack(side="left", padx=6)

    txt_titulo.focus_set()
