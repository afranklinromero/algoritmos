from dominio.venta import Venta
import os

RUTA = "app/datos/ventas.txt"

def cargar_ventas():
    if not os.path.exists(RUTA):
        return []
    with open(RUTA, "r") as f:
        return [Venta.from_line(x) for x in f.readlines()]

def guardar_ventas(lista):
    with open(RUTA, "w") as f:
        for v in lista:
            f.write(v.to_line())

def agregar_venta(id, cliente_id, producto_id, cantidad):
    lista = cargar_ventas()
    lista.append(Venta(id, cliente_id, producto_id, cantidad))
    guardar_ventas(lista)

def eliminar_venta(id):
    lista = cargar_ventas()
    lista = [v for v in lista if v.id != id]
    guardar_ventas(lista)
