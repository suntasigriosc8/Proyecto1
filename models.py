import dataclasses
from typing import Optional

@dataclasses.dataclass
class Producto:
    id: Optional[int]
    nombre: str
    cantidad: int
    precio: float

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "cantidad": self.cantidad, "precio": self.precio}

    @classmethod
    def from_row(cls, row):
        if row is None:
            return None
        return cls(id=row[0], nombre=row[1], cantidad=row[2], precio=row[3])