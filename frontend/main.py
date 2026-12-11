from tkinter import *

from agregar_libro import agregar_libro
from editar_libro import editar_libro
from eliminar_libro import eliminar_libro


frmPrincipal = Tk()
frmPrincipal.title("LibrOS - Sistema de Biblioteca")
frmPrincipal.geometry("600x520")
frmPrincipal.config(bg="white")
frmPrincipal.resizable(False, False)


Label(
    frmPrincipal,
    text="LibrOS",
    bg="white",
    fg="green",
    font=("Arial", 24, "bold")
).pack(pady=(20, 5))

Label(
    frmPrincipal,
    text="Sistema de Biblioteca",
    bg="white",
    fg="black",
    font=("Arial", 12)
).pack(pady=(0, 15))


Menu = LabelFrame(
    frmPrincipal,
    text="Menu de Opciones",
    bg="green",
    fg="white",
    font=("Arial", 14)
)
Menu.pack(padx=30, pady=10, fill="both", expand=True)


BtnAgregar = Button(
    Menu,
    text="Agregar Libro",
    font=("Courier", 14),
    bg="white",
    fg="green",
    command=lambda: agregar_libro(frmPrincipal)
)
BtnAgregar.pack(pady=(15, 5), padx=40, fill="x")


BtnEditar = Button(
    Menu,
    text="Editar Libro",
    font=("Courier", 14),
    bg="white",
    fg="green",
    command=lambda: editar_libro(frmPrincipal)
)
BtnEditar.pack(pady=5, padx=40, fill="x")


BtnEliminar = Button(
    Menu,
    text="Eliminar Libro",
    font=("Courier", 14),
    bg="white",
    fg="green",
    command=lambda: eliminar_libro(frmPrincipal)
)
BtnEliminar.pack(pady=5, padx=40, fill="x")


BtnSalir = Button(
    Menu,
    text="Salir",
    font=("Courier", 14),
    bg="white",
    fg="green",
    command=frmPrincipal.destroy
)
BtnSalir.pack(pady=(5, 15), padx=40, fill="x")


frmPrincipal.mainloop()
