from dominio.cliente import Cliente
import os

RUTA = "app/datos/clientes.txt"

def cargar_clientes():
    if not os.path.exists(RUTA):
        return []
    with open(RUTA, "r") as f:
        return [Cliente.from_line(x) for x in f.readlines()]

def guardar_clientes(lista):
    with open(RUTA, "w") as f:
        for c in lista:
            f.write(c.to_line())

def agregar_cliente(id, nombre, email):
    lista = cargar_clientes()
    lista.append(Cliente(id, nombre, email))
    guardar_clientes(lista)

def modificar_cliente(id, nuevo_nombre, nuevo_email):
    lista = cargar_clientes()
    for c in lista:
        if c.id == id:
            c.nombre = nuevo_nombre
            c.email = nuevo_email
    guardar_clientes(lista)

def eliminar_cliente(id):
    lista = cargar_clientes()
    lista = [c for c in lista if c.id != id]
    guardar_clientes(lista)
