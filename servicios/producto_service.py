from dominio.producto import Producto
import os

RUTA = "app/datos/productos.txt"

def cargar_productos():
    if not os.path.exists(RUTA):
        return []
    with open(RUTA, "r") as f:
        return [Producto.from_line(x) for x in f.readlines()]

def guardar_productos(lista):
    with open(RUTA, "w") as f:
        for p in lista:
            f.write(p.to_line())

def agregar_producto(id, nombre, precio):
    lista = cargar_productos()
    lista.append(Producto(id, nombre, precio))
    guardar_productos(lista)

def modificar_producto(id, nuevo_nombre, nuevo_precio):
    lista = cargar_productos()
    for p in lista:
        if p.id == id:
            p.nombre = nuevo_nombre
            p.precio = float(nuevo_precio)
    guardar_productos(lista)

def eliminar_producto(id):
    lista = cargar_productos()
    lista = [p for p in lista if p.id != id]
    guardar_productos(lista)
