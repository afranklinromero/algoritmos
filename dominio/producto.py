class Producto:
    def __init__(self, id, nombre, precio):
        self.id = id
        self.nombre = nombre
        self.precio = float(precio)

    def to_line(self):
        return f"{self.id};{self.nombre};{self.precio}\n"

    @staticmethod
    def from_line(line):
        id, nombre, precio = line.strip().split(";")
        return Producto(id, nombre, precio)