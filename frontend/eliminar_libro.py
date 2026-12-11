import tkinter as tk
from tkinter import messagebox

from conexion import obtener, eliminar


def eliminar_libro(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Eliminar Libro")
    ventana.geometry("660x520")
    ventana.config(bg="#F6F8F7")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Eliminar libro",
        bg="#F6F8F7",
        fg="#1E6F5C",
        font=("Segoe UI", 20, "bold")
    ).pack(pady=(18, 4))

    tk.Label(
        ventana,
        text="Selecciona un libro de la lista y pulsa Eliminar.",
        bg="#F6F8F7",
        fg="#4B5563",
        font=("Segoe UI", 10)
    ).pack(pady=(0, 10))

    marco_lista = tk.Frame(ventana, bg="#F6F8F7")
    marco_lista.pack(padx=24, fill="both", expand=True)

    lista = tk.Listbox(
        marco_lista,
        font=("Consolas", 11),
        height=12,
        bg="white",
        fg="#1F2937",
        selectbackground="#F9DADA",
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

    lbl_total = tk.Label(
        ventana,
        text="Total de libros: 0",
        bg="#F6F8F7",
        fg="#4B5563",
        font=("Segoe UI", 10)
    )
    lbl_total.pack(pady=(8, 0))

    def cargar():
        # Pedir los libros al backend
        respuesta = obtener("/api/libros")

        libros.clear()
        lista.delete(0, tk.END)

        if isinstance(respuesta, dict) and "error" in respuesta:
            lbl_total.config(text="Total de libros: 0")
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        # Mostrar cada libro en la lista
        for libro in respuesta:
            libros.append(libro)
            lista.insert(tk.END, f'{libro["Id"]}  |  {libro["Titulo"]}  |  {libro["Autor"]}')

        lbl_total.config(text=f"Total de libros: {len(respuesta)}")

    def borrar():
        # Saber que libro se selecciono en la lista
        seleccion = lista.curselection()

        if not seleccion:
            messagebox.showwarning(
                "Aviso",
                "Selecciona un libro de la lista.",
                parent=ventana
            )
            return

        libro = libros[seleccion[0]]

        # Pedir confirmacion antes de eliminar
        confirmar = messagebox.askyesno(
            "Confirmar eliminacion",
            f"¿Eliminar el libro '{libro['Titulo']}'?\n\nEsta accion no se puede deshacer.",
            parent=ventana
        )

        if not confirmar:
            return

        respuesta = eliminar("/api/libros/" + str(libro["Id"]))

        if isinstance(respuesta, dict) and "error" in respuesta:
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        messagebox.showinfo(
            "Libro eliminado",
            respuesta.get("mensaje", "Libro eliminado correctamente."),
            parent=ventana
        )

        # Refrescar la lista (queda limpia, sin la seleccion anterior)
        cargar()

    botones = tk.Frame(ventana, bg="#F6F8F7")
    botones.pack(pady=16)

    tk.Button(
        botones,
        text="Eliminar",
        command=borrar,
        bg="#C94A4A",
        fg="white",
        activebackground="#B23B3B",
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        width=12,
        bd=0,
        pady=6,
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
