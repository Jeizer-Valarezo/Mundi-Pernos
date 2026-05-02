from flask import Flask, jsonify, render_template

from db import get_products, init_db, seed_data

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/productos")
def productos():
    return jsonify(get_products())


def bootstrap() -> None:
    init_db()
    seed_data()


if __name__ == "__main__":
    bootstrap()
    app.run(debug=True)
