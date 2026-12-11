import tkinter as tk
from tkinter import messagebox

from conexion import obtener


def ver_libros(inicio):
    ventana = tk.Toplevel(inicio)
    ventana.title("Ver Libros")
    ventana.geometry("640x480")
    ventana.config(bg="#F6F8F7")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Lista de Libros",
        bg="#F6F8F7",
        fg="#1E6F5C",
        font=("Segoe UI", 20, "bold")
    ).pack(pady=(18, 4))

    lbl_total = tk.Label(
        ventana,
        text="Total de libros: 0",
        bg="#F6F8F7",
        fg="#4B5563",
        font=("Segoe UI", 11)
    )
    lbl_total.pack(pady=(0, 10))

    marco_lista = tk.Frame(ventana, bg="#F6F8F7")
    marco_lista.pack(padx=24, fill="both", expand=True)

    lista = tk.Listbox(
        marco_lista,
        font=("Consolas", 11),
        height=14,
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

    def cargar():
        respuesta = obtener("/api/libros")
        lista.delete(0, tk.END)

        if isinstance(respuesta, dict) and "error" in respuesta:
            lbl_total.config(text="Total de libros: 0")
            messagebox.showerror("Error", respuesta["error"], parent=ventana)
            return

        for libro in respuesta:
            lista.insert(
                tk.END,
                f'{libro["Id"]}  |  {libro["Titulo"]}  |  {libro["Autor"]}'
            )

        lbl_total.config(text=f"Total de libros: {len(respuesta)}")

    botones = tk.Frame(ventana, bg="#F6F8F7")
    botones.pack(pady=16)

    tk.Button(
        botones,
        text="Actualizar",
        command=cargar,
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
        text="Cerrar",
        command=ventana.destroy,
        bg="white",
        fg="#1F2937",
        activebackground="#F0F0F0",
        font=("Segoe UI", 11, "bold"),
        width=12,
        bd=1,
        relief="solid",
        pady=5,
        cursor="hand2"
    ).pack(side="left", padx=6)

    cargar()
