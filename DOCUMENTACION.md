# API REST - Personajes RPG CRUD

API REST que fue desarrollada con Python y FLask con el fin de la gestión de personajes de un juego rol y simulación de batalla entre estos.

## Tecnologías Utilizadas
- Python
- Flask

## Instalación y ejecución del código

### 1. Clonar o descomprimir el repositorio
```bash
cd api_proyecto
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```
### Se puede usar Thunder Client (VS Code) o Postman para probar los endpoints, en mi caso yo utilice Thunder Client

### 3. Correr el servidor
```bash
python app.py
```
El servidor quedará corriendo en `http://127.0.0.1:5000`

## Estructura del proyecto
```
api_proyecto/
├── app.py               # Punto de entrada, registro de Blueprints
├── models.py            # Almacenamiento en memoria y operaciones CRUD
├── requirements.txt     # Dependencias
└── routes/
    ├── __init__.py
    ├── personajes.py    # Endpoints CRUD de personajes
    └── batallas.py      # Endpoint de simulación de batalla
```

## Endpoints
### Personajes
| Método | Ruta | Proposito |
|---|---|---|
| POST | `/personajes` | Creación del personaje |
| GET | `/personajes` | Muestra un listado de los personajes existentes |
| GET | `/personajes/<id>` | COnsultar el personaje por su ID |
| PUT | `/personajes/<id>` | Actualizar la información del personaje |
| DELETE | `/personajes/<id>` | Se elimina al personaje con dicha ID |

### Batallas
| Método | Ruta | Proposito |
|---|---|---|
| POST | `/batalla` | Se busca simular la batalla entre 2 personajes previamente creados |

### Crear personaje
### Ejemplo:
POST `http://127.0.0.1:5000/personajes`
```json
{
  "nombre": "Smasher Khal",
  "color_piel": "gris oscuro",
  "raza": "Orco",
  "fuerza": 75,
  "agilidad": 20,
  "magia": 15,
  "conocimiento": 30
}
```

Respuesta:
```json
{
  "id": 1,
  "nombre": "Smasher Khal",
  "color_piel": "gris oscuro",
  "raza": "Orco",
  "clase": "Guerrero",
  "fuerza": 75,
  "agilidad": 20,
  "magia": 15,
  "conocimiento": 30
}
```

### Listar todos los personajes
GET `http://127.0.0.1:5000/personajes`

### Consultar personaje por ID
GET `http://127.0.0.1:5000/personajes/1`

### Actualizar personaje
PUT `http://127.0.0.1:5000/personajes/1`
```json
{
  "fuerza": 90,
  "conocimiento": 45
}
```

### Eliminar personaje
DELETE `http://127.0.0.1:5000/personajes/1`

### Simular batalla
POST `http://127.0.0.1:5000/batalla`
```json
{
  "id1": 1,
  "id2": 2
}
```

### Ejemplo de respuesta de batalla
```json
{
  "ganador": "Lyara la Sabia",
  "resumen": "Lyara la Sabia salió victorioso gracias a su ventaja como Hechicero.",
  "estilo_de_combate": {
    "Kael el Destructor": "⚔️  Smasher Khal carga con fuerza bruta (Guerrero) — poder: 220.85",
    "Lyara la Sabia": "🔮 Lyara la Sabia lanza conjuros devastadores (Hechicero) — poder: 315.63"
  },
  "puntajes": {
    "Kael el Destructor": 220.85,
    "Lyara la Sabia": 315.63
  },
  "detalle": {
    "Kael el Destructor": {
      "raza": "Orco",
      "clase": "Guerrero",
      "fuerza": 75,
      "agilidad": 20,
      "magia": 15,
      "conocimiento": 30
    },
    "Lyara la Sabia": {
      "raza": "Elfo",
      "clase": "Hechicero",
      "fuerza": 20,
      "agilidad": 55,
      "magia": 80,
      "conocimiento": 70
    }
  }
}
```

## Sistema de Clases

Cada personaje recibe automáticamente una clase según su estadística dominante:
```
Fuerza   → Guerrero   (especialista en daño físico)
Agilidad → Explorador (especialista en velocidad y esquiva)
Magia    → Hechicero  (especialista en ataques mágicos)
Conocimiento → Sabio  (especialista en estrategia y bonus)
```

## Sistema de Razas

Cada raza tiene multiplicadores unicos pensados según sus caracteristicas para dar más juego al combate:

| Raza | Fuerza | Agilidad | Magia | Conocimiento |
|---|---|---|---|---|
| Orco | x1.3 | x0.8 | x0.9 | x1.0 |
| Elfo | x0.8 | x1.3 | x1.2 | x1.1 |
| Humano | x1.0 | x1.0 | x1.0 | x1.2 |
| Enano | x1.2 | x0.9 | x0.8 | x1.3 |
| Demonio | x1.1 | x1.1 | x1.3 | x0.9 |
| (otras) | x1.0 | x1.0 | x1.0 | x1.0 |

## Lógica de combate

Cada estadística tiene un peso diferente en la batalla, y el multiplicador de raza se aplica sobre cada una:

- **Fuerza x1.6** — daño físico base
- **Agilidad x1.0** — ventaja de velocidad
- **Magia x1.3** — ataque especial con aleatoriedad (±15%)
- **Conocimiento x1.1** — bonus estratégico

La fórmula final es:
```
poder = (fuerza × 1.6 × mult_raza_fuerza)
      + (agilidad × 1.0 × mult_raza_agilidad)
      + (magia × 1.3 ± 15% × mult_raza_magia)
      + (conocimiento × 1.1 × mult_raza_conocimiento)
```

El personaje con mayor poder total gana la batalla.