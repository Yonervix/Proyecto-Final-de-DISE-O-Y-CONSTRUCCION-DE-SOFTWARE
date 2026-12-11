import tkinter as tk
from tkinter import messagebox

from conexion import obtener, actualizar


def editar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Editar Libro")
    ventana.geometry("660x600")
    ventana.config(bg="#F6F8F7")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Editar libro",
        bg="#F6F8F7",
        fg="#1E6F5C",
        font=("Segoe UI", 20, "bold")
    ).pack(pady=(18, 4))

    tk.Label(
        ventana,
        text="Selecciona un libro de la lista, cambia los datos y pulsa Guardar cambios.",
        bg="#F6F8F7",
        fg="#4B5563",
        font=("Segoe UI", 10)
    ).pack(pady=(0, 10))

    marco_lista = tk.Frame(ventana, bg="#F6F8F7")
    marco_lista.pack(padx=24, fill="x")

    lista = tk.Listbox(
        marco_lista,
        font=("Consolas", 11),
        height=9,
        bg="white",
        fg="#1F2937",
        selectbackground="#D7EFE8",
        selectforeground="#1F2937",
        highlightthickness=1,
        highlightbackground="#C9D6D2",
        bd=0
    )
    lista.pack(side="left", fill="both", expand=True)

    scroll = tk.Scrollbar(marco_lista, orient="vertical", command=lista.yview)
    scroll.pack(side="right", fill="y")
    lista.config(yscrollcommand=scroll.set)

    # Aqui se guardan los libros que llegan de la API
    libros = []

    # Id del libro que se esta editando (None si no hay seleccion)
    libro_actual = {"id": None}

    formulario = tk.Frame(ventana, bg="#F6F8F7")
    formulario.pack(padx=30, pady=(12, 0), fill="x")

    tk.Label(
        formulario,
        text="Titulo:",
        bg="#F6F8F7",
        fg="#1F2937",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w", pady=(6, 2))

    txt_titulo = tk.Entry(formulario, width=40, font=("Segoe UI", 12), bd=1, relief="solid")
    txt_titulo.pack(fill="x", ipady=4)

    tk.Label(
        formulario,
        text="Autor:",
        bg="#F6F8F7",
        fg="#1F2937",
        font=("Segoe UI", 11, "bold")
    ).pack(anchor="w", pady=(10, 2))

    txt_autor = tk.Entry(formulario, width=40, font=("Segoe UI", 12), bd=1, relief="solid")
    txt_autor.pack(fill="x", ipady=4)

    def limpiar_campos():
        libro_actual["id"] = None
        txt_titulo.delete(0, tk.END)
        txt_autor.delete(0, tk.END)
        lista.selection_clear(0, tk.END)

    def cargar():
        # Pedir los libros al backend
        respuesta = obtener("/api/libros")

        libros.clear()
        lista.delete(0, tk.END)
        limpiar_campos()

        if isinstance(respuesta, dict) and "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        # Mostrar cada libro en la lista
        for libro in respuesta:
            libros.append(libro)
            lista.insert(tk.END, f'{libro["Id"]}  |  {libro["Titulo"]}  |  {libro["Autor"]}')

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
                "Selecciona un libro de la lista.",
                parent=ventana
            )
            return

        titulo = txt_titulo.get().strip()
        autor = txt_autor.get().strip()

        if not titulo or not autor:
            messagebox.showwarning(
                "Datos incompletos",
                "Titulo y autor son obligatorios.",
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
            "Libro actualizado",
            respuesta.get("mensaje", "Libro actualizado correctamente."),
            parent=ventana
        )

        # Refrescar la lista y limpiar campos
        cargar()

    botones = tk.Frame(ventana, bg="#F6F8F7")
    botones.pack(pady=18)

    tk.Button(
        botones,
        text="Guardar cambios",
        command=guardar,
        bg="#1E6F5C",
        fg="white",
        activebackground="#195C4D",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        width=14,
        bd=0,
        pady=6,
        cursor="hand2"
    ).pack(side="left", padx=6)

    tk.Button(
        botones,
        text="Limpiar",
        command=limpiar_campos,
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

    # Cargar la lista al abrir la ventana
    cargar()
