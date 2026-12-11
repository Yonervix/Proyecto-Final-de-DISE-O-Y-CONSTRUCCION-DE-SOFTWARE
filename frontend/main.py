from tkinter import Tk, Label, LabelFrame, Button

from agregar_libro import agregar_libro
from ver_libros import ver_libros
from editar_libro import editar_libro
from eliminar_libro import eliminar_libro


COLOR_FONDO = "#F6F8F7"
COLOR_PRINCIPAL = "#1E6F5C"
COLOR_TEXTO = "#1F2937"
COLOR_BLANCO = "white"

frmPrincipal = Tk()
frmPrincipal.title("LibrOS - Sistema de Biblioteca")
frmPrincipal.geometry("620x560")
frmPrincipal.config(bg=COLOR_FONDO)
frmPrincipal.resizable(False, False)


Label(
    frmPrincipal,
    text="LibrOS",
    bg=COLOR_FONDO,
    fg=COLOR_PRINCIPAL,
    font=("Segoe UI", 28, "bold")
).pack(pady=(28, 4))

Label(
    frmPrincipal,
    text="Sistema de gestion de biblioteca",
    bg=COLOR_FONDO,
    fg="#4B5563",
    font=("Segoe UI", 12)
).pack(pady=(0, 18))


menu = LabelFrame(
    frmPrincipal,
    text="  Menu de opciones  ",
    bg=COLOR_FONDO,
    fg=COLOR_PRINCIPAL,
    font=("Segoe UI", 12, "bold"),
    bd=2,
    relief="groove",
    padx=20,
    pady=10
)
menu.pack(padx=40, pady=10, fill="both", expand=True)


def crear_boton(texto, comando, color_fondo=COLOR_BLANCO, color_texto=COLOR_PRINCIPAL):
    return Button(
        menu,
        text=texto,
        font=("Segoe UI", 12, "bold"),
        bg=color_fondo,
        fg=color_texto,
        activebackground="#E8F3F0",
        activeforeground=COLOR_PRINCIPAL,
        command=comando,
        bd=1,
        relief="solid",
        pady=8,
        cursor="hand2"
    )


BtnVer = crear_boton("Ver libros", lambda: ver_libros(frmPrincipal))
BtnVer.pack(pady=(12, 6), padx=30, fill="x")

BtnAgregar = crear_boton("Agregar libro", lambda: agregar_libro(frmPrincipal))
BtnAgregar.pack(pady=6, padx=30, fill="x")

BtnEditar = crear_boton("Editar libro", lambda: editar_libro(frmPrincipal))
BtnEditar.pack(pady=6, padx=30, fill="x")

BtnEliminar = crear_boton("Eliminar libro", lambda: eliminar_libro(frmPrincipal))
BtnEliminar.pack(pady=6, padx=30, fill="x")

BtnSalir = Button(
    menu,
    text="Salir",
    font=("Segoe UI", 12, "bold"),
    bg="#FDECEC",
    fg="#B23B3B",
    activebackground="#F9DADA",
    activeforeground="#B23B3B",
    command=frmPrincipal.destroy,
    bd=1,
    relief="solid",
    pady=8,
    cursor="hand2"
)
BtnSalir.pack(pady=(6, 12), padx=30, fill="x")


frmPrincipal.mainloop()
