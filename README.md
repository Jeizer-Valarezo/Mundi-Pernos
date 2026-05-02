# POS Local MVP (Flask + SQLite)

## Ejecutar

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install flask
python app.py
```

Luego abre `http://127.0.0.1:5000`.

## Qué incluye (Fase 1)

- Base de datos SQLite con tablas: `productos`, `proveedores`, `ventas`, `detalle_venta`.
- API `/api/productos`.
- Interfaz local con grid de productos y carrito lateral.
- Cálculo de cantidades y total en tiempo real.
