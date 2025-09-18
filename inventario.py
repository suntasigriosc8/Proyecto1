from typing import List, Dict, Set
from collections import defaultdict
from models import Producto, categoria # Asegúrate de tener un archivo models.py con la clase Producto y categoría definida
from repository import ProductoRepository, categoriaRepository # Asegúrate de tener un archivo repository.py con la clase ProductoRepository definida

# Clase inventario

class Inventario:
    def __init__(self):
        self.productos: Dict[int, Producto] = {}
        self.repo = ProductoRepository()

    def agregar_producto(self, producto: Producto) -> None:
        self.repo.agregar_producto(producto)
        self.productos[producto.id] = producto

    def eliminar_producto(self, producto_id: int) -> None:
        self.repo.eliminar_producto(producto_id)
        if producto_id in self.productos:
            del self.productos[producto_id]

    def actualizar_producto(self, producto_id: int, nombre: str, cantidad: int, precio: float) -> None:
        if producto_id in self.productos:
            producto = self.productos[producto_id]
            producto.nombre = nombre
            producto.cantidad = cantidad
            producto.precio = precio
            self.repo.actualizar_producto(producto)

    def buscar_producto(self, producto_id: int) -> Producto:
        return self.productos.get(producto_id, None)

    def mostrar_productos(self) -> List[Producto]:
        return list(self.productos.values())

    def cargar_productos(self) -> None:
        self.productos = self.repo.obtener_productos()