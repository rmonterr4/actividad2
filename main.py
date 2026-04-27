from flask import Flask, jsonify
from app.routes.personajes import personajes_bp
from app.routes.batalla import batalla_bp

app = Flask(__name__)
app.json.sort_keys = False  # Preserva el orden de las claves en las respuestas JSON

app.register_blueprint(personajes_bp)
app.register_blueprint(batalla_bp)


@app.get("/")
def raiz():
    """Endpoint de bienvenida / health check."""
    return jsonify({
        "estado": "activo",
        "version": "1.0.0",
        "mensaje": "RPG Battle API funcionando correctamente.",
        "endpoints": {
            "personajes": "/personajes",
            "batalla": "/batalla"
        }
    })


if __name__ == "__main__":
    app.run(debug=True)
