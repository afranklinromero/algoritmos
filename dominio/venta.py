class Venta:
    def __init__(self, id, cliente_id, producto_id, cantidad):
        self.id = id
        self.cliente_id = cliente_id
        self.producto_id = producto_id
        self.cantidad = int(cantidad)

    def to_line(self):
        return f"{self.id};{self.cliente_id};{self.producto_id};{self.cantidad}\n"

    @staticmethod
    def from_line(line):
        id, cliente_id, producto_id, cantidad = line.strip().split(";")
        return Venta(id, cliente_id, producto_id, cantidad)
