import sqlite3
from pathlib import Path

db_libreria = Path(__file__).resolve().parent / "libreria.db"


def conexion():
    conex = sqlite3.connect(db_libreria)
    conex.row_factory = sqlite3.Row
    return conex


def tablas_db():
    with conexion() as conex:

        #------------------------- Libro -------------------------

        conex.execute("""
            create table if not exists Libro (
             Id integer primary key autoincrement,
             Titulo text not null,
             Autor text not null
             )
         """)
