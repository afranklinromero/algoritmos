import tkinter as tk
from tkinter import ttk, messagebox

# importamos servicios

import servicios.venta_service as VentaSrv

import servicios.cliente_service as ClienteSrv
import servicios.producto_service as ProductoSrv    
from servicios.cliente_service import agregar_cliente, modificar_cliente, eliminar_cliente, cargar_clientes
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema con Tkinter en Capas")
        self.root.geometry("900x500")

        self.crear_menu_lateral()

        # Frame del contenido
        self.contenido = tk.Frame(self.root, bg="white")
        self.contenido.pack(side="right", fill="both", expand=True)

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    # ----------------------
    # MENÚ LATERAL
    # ----------------------
    def crear_menu_lateral(self):
        menu = tk.Frame(self.root, bg="#2c3e50", width=200)
        menu.pack(side="left", fill="y")

        botones = [
            ("Clientes", self.vista_clientes),
            ("Productos", self.vista_productos),
            ("Ventas", self.vista_ventas),
        ]

        for texto, comando in botones:
            tk.Button(
                menu,
                text=texto,
                fg="white",
                bg="#34495e",
                relief="flat",
                command=comando,
                height=2
            ).pack(fill="x", pady=5)




    def crear_tabla(self, parent, columnas, datos):
        tabla = ttk.Treeview(parent, columns=columnas, show="headings", height=8)

        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=120)

        for fila in datos:
            tabla.insert("", tk.END, values=fila)

        tabla.pack(fill="x", pady=20)
        return tabla
    # ----------------------
    # CRUD CLIENTES
    # ----------------------
    def vista_clientes(self):
        self.limpiar_contenido()

        tk.Label(self.contenido, text="Gestión de Clientes", font=("Arial", 16)).pack()

        frame = tk.Frame(self.contenido)
        frame.pack(pady=20)

        tk.Label(frame, text="ID").grid(row=0, column=0)
        tk.Label(frame, text="Nombre").grid(row=1, column=0)
        tk.Label(frame, text="Email").grid(row=2, column=0)

        id_e = tk.Entry(frame)
        nombre_e = tk.Entry(frame)
        email_e = tk.Entry(frame)

        id_e.grid(row=0, column=1)
        nombre_e.grid(row=1, column=1)
        email_e.grid(row=2, column=1)

        def agregar():
            
            ClienteSrv.agregar_cliente(id_e.get(), nombre_e.get(), email_e.get())
            messagebox.showinfo("OK", "Cliente agregado")

        def modificar():
            ClienteSrv.modificar_cliente(id_e.get(), nombre_e.get(), email_e.get())
            messagebox.showinfo("OK", "Cliente modificado")

        def eliminar():
            ClienteSrv.eliminar_cliente(id_e.get())
            messagebox.showinfo("OK", "Cliente eliminado")

        tk.Button(frame, text="Agregar", command=agregar).grid(row=3, column=0)
        tk.Button(frame, text="Modificar", command=modificar).grid(row=3, column=1)
        tk.Button(frame, text="Eliminar", command=eliminar).grid(row=3, column=2)
        # ----------------------
        # TABLA DE CLIENTES
        # ----------------------
        lista = ClienteSrv.cargar_clientes()

        datos = [(c.id, c.nombre, c.email) for c in lista]

        columnas = ("ID", "Nombre", "Email")

        self.crear_tabla(self.contenido, columnas, datos)
    # ----------------------
    # CRUD PRODUCTOS
    # ----------------------
    def vista_productos(self):
        self.limpiar_contenido()

        tk.Label(self.contenido, text="Gestión de Productos", font=("Arial", 16)).pack()

        frame = tk.Frame(self.contenido)
        frame.pack(pady=20)

        tk.Label(frame, text="ID").grid(row=0, column=0)
        tk.Label(frame, text="Nombre").grid(row=1, column=0)
        tk.Label(frame, text="Precio").grid(row=2, column=0)

        id_e = tk.Entry(frame)
        nombre_e = tk.Entry(frame)
        precio_e = tk.Entry(frame)

        id_e.grid(row=0, column=1)
        nombre_e.grid(row=1, column=1)
        precio_e.grid(row=2, column=1)

        def agregar():
            ProductoSrv.agregar_producto(id_e.get(), nombre_e.get(), precio_e.get())
            messagebox.showinfo("OK", "Producto agregado")

        def modificar():
            ProductoSrv.modificar_producto(id_e.get(), nombre_e.get(), precio_e.get())
            messagebox.showinfo("OK", "Producto modificado")

        def eliminar():
            ProductoSrv.eliminar_producto(id_e.get())
            messagebox.showinfo("OK", "Producto eliminado")

        tk.Button(frame, text="Agregar", command=agregar).grid(row=3, column=0)
        tk.Button(frame, text="Modificar", command=modificar).grid(row=3, column=1)
        tk.Button(frame, text="Eliminar", command=eliminar).grid(row=3, column=2)
    # ----------------------
        # TABLA DE PRODUCTOS
        # ----------------------
        lista = ProductoSrv.cargar_productos()

        datos = [(p.id, p.nombre, p.precio) for p in lista]

        columnas = ("ID", "Nombre", "Precio")

        self.crear_tabla(self.contenido, columnas, datos)
    # ----------------------
    # CRUD VENTAS
    # ----------------------
    def vista_ventas(self):
        self.limpiar_contenido()

        tk.Label(self.contenido, text="Gestión de Ventas", font=("Arial", 16)).pack()

        frame = tk.Frame(self.contenido)
        frame.pack(pady=20)

        tk.Label(frame, text="ID Venta").grid(row=0, column=0)
        tk.Label(frame, text="ID Cliente").grid(row=1, column=0)
        tk.Label(frame, text="ID Producto").grid(row=2, column=0)
        tk.Label(frame, text="Cantidad").grid(row=3, column=0)

        id_e = tk.Entry(frame)
        cliente_e = tk.Entry(frame)
        producto_e = tk.Entry(frame)
        cantidad_e = tk.Entry(frame)

        id_e.grid(row=0, column=1)
        cliente_e.grid(row=1, column=1)
        producto_e.grid(row=2, column=1)
        cantidad_e.grid(row=3, column=1)

        def agregar():
            VentaSrv.agregar_venta(id_e.get(), cliente_e.get(), producto_e.get(), cantidad_e.get())
            messagebox.showinfo("OK", "Venta agregada")

        tk.Button(frame, text="Registrar Venta", command=agregar).grid(row=4, column=0, columnspan=2)
        # ----------------------
        # TABLA DE VENTAS
        # ----------------------
        lista = VentaSrv.cargar_ventas()

        datos = [(v.id, v.id_cliente, v.id_producto, v.cantidad) for v in lista]

        columnas = ("ID Venta", "ID Cliente", "ID Producto", "Cantidad")

        self.crear_tabla(self.contenido, columnas, datos)

# Lanzar App
root = tk.Tk()
app = App(root)
root.mainloop()
