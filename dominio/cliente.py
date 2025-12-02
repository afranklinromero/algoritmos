class Cliente:
    def __init__(self, id, nombre, email):
        self.id = id
        self.nombre = nombre
        self.email = email

    def to_line(self):
        return f"{self.id};{self.nombre};{self.email}\n"

    @staticmethod
    def from_line(line):
        id, nombre, email = line.strip().split(";")
        return Cliente(id, nombre, email)