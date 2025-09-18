import sqlite3
from typing import Dict, List, Optional
from models import Producto
from db_setup import DB_PATH  # DB_PATH definido en db_setup

class ProductoRepository:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path

    def _conn(self):
        return sqlite3.connect(self.db_path)

    def add(self, producto: Producto) -> int:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)",
                    (producto.nombre, producto.cantidad, producto.precio))
        conn.commit()
        producto_id = cur.lastrowid
        conn.close()
        return producto_id

    def get_all(self) -> List[Producto]:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, cantidad, precio FROM productos ORDER BY id")
        rows = cur.fetchall()
        conn.close()
        return [Producto.from_row(r) for r in rows]

    def get(self, producto_id: int) -> Optional[Producto]:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, cantidad, precio FROM productos WHERE id = ?", (producto_id,))
        row = cur.fetchone()
        conn.close()
        return Producto.from_row(row)

    def update(self, producto: Producto) -> None:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("UPDATE productos SET nombre=?, cantidad=?, precio=? WHERE id=?",
                    (producto.nombre, producto.cantidad, producto.precio, producto.id))
        conn.commit()
        conn.close()

    def delete(self, producto_id: int) -> None:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("DELETE FROM productos WHERE id=?", (producto_id,))
        conn.commit()
        conn.close()

    def search_by_name(self, q: str) -> List[Producto]:
        conn = self._conn()
        cur = conn.cursor()
        cur.execute("SELECT id, nombre, cantidad, precio FROM productos WHERE nombre LIKE ?",
                    (f"%{q}%",))
        rows = cur.fetchall()
        conn.close()
        return [Producto.from_row(r) for r in rows]

class Inventario:
    def __init__(self, repo: ProductoRepository):
        self.repo = repo
        self.productos: Dict[int, Producto] = {}
        self.cargar()

    def cargar(self):
        for p in self.repo.get_all():
            self.productos[p.id] = p

    def todos(self) -> List[Producto]:
        return list(self.productos.values())

    def agregar(self, producto: Producto) -> Producto:
        producto.id = self.repo.add(producto)
        self.productos[producto.id] = producto
        return producto

    def eliminar(self, producto_id: int) -> bool:
        if producto_id in self.productos:
            self.repo.delete(producto_id)
            del self.productos[producto_id]
            return True
        return False

    def actualizar(self, producto_id: int, nombre: str = None, cantidad: int = None, precio: float = None) -> Optional[Producto]:
        prod = self.productos.get(producto_id)
        if not prod:
            return None
        if nombre is not None:
            prod.nombre = nombre
        if cantidad is not None:
            prod.cantidad = cantidad
        if precio is not None:
            prod.precio = precio
        self.repo.update(prod)
        return prod

    def buscar_por_nombre(self, q: str) -> List[Producto]:
        # uso repo para búsqueda en DB y dict para búsquedas rápidas
        return self.repo.search_by_name(q)