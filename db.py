import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "pos.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


def seed_data() -> None:
    with get_connection() as conn:
        existing = conn.execute("SELECT COUNT(*) AS c FROM productos").fetchone()["c"]
        if existing:
            return

        conn.executemany(
            "INSERT INTO proveedores (nombre, descuento) VALUES (?, ?)",
            [
                ("Distribuidora Central", 0.05),
                ("Mercado Norte", 0.03),
            ],
        )

        proveedores = conn.execute("SELECT id, nombre FROM proveedores").fetchall()
        by_name = {row["nombre"]: row["id"] for row in proveedores}

        conn.executemany(
            """
            INSERT INTO productos (codigo, nombre, precio, stock, proveedor_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                ("P001", "Café molido 250g", 4.50, 30, by_name["Distribuidora Central"]),
                ("P002", "Azúcar 1kg", 2.10, 25, by_name["Mercado Norte"]),
                ("P003", "Leche UHT 1L", 1.75, 40, by_name["Distribuidora Central"]),
                ("P004", "Galletas surtidas", 3.20, 20, by_name["Mercado Norte"]),
            ],
        )


def get_products() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT p.id, p.codigo, p.nombre, p.precio, p.stock, pr.nombre AS proveedor
            FROM productos p
            LEFT JOIN proveedores pr ON pr.id = p.proveedor_id
            ORDER BY p.nombre
            """
        ).fetchall()
    return [dict(row) for row in rows]
