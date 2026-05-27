# 💘 App de Citas Románticas – API REST

API REST construida con **FastAPI** y **MongoDB** para gestionar perfiles, matches y mensajes de una aplicación de citas románticas.

---

## Requisitos

- Python 3.10+
- MongoDB corriendo localmente en el puerto `27017` (o usar MongoDB Atlas)

---

## Instalación y ejecución

```bash
# 1. Clonar o descomprimir el proyecto
cd app_citas

# 2. Crear entorno virtual
python -m venv venv

# En Windows:
venv\Scripts\activate
# En Mac/Linux:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Editar .env si se usa MongoDB Atlas

# 5. Ejecutar la API
fastapi dev app/main.py
```

La API queda disponible en: `http://localhost:8000`
Documentación interactiva: `http://localhost:8000/docs`

---

## Colecciones en MongoDB

### 🧑 Perfiles
Representa a cada usuario de la aplicación.

| Campo       | Tipo     | Descripción                        |
|-------------|----------|------------------------------------|
| nombre      | str      | Nombre completo del usuario        |
| edad        | int      | Edad (entre 18 y 99)               |
| ciudad      | str      | Ciudad de residencia               |
| intereses   | list[str]| Lista de intereses o hobbies       |
| biografia   | str      | Descripción personal               |
| activo      | bool     | Si el perfil está activo           |

### 💞 Matches
Representa la conexión entre dos perfiles que se gustaron mutuamente.

| Campo        | Tipo | Descripción                        |
|--------------|------|------------------------------------|
| id_perfil_1  | str  | ID del primer perfil               |
| id_perfil_2  | str  | ID del segundo perfil              |
| activo       | bool | Si el match está activo            |
| fecha_match  | str  | Fecha en que se produjo el match   |

### 💬 Mensajes
Representa los mensajes enviados dentro de una conversación entre dos perfiles.

| Campo            | Tipo | Descripción                          |
|------------------|------|--------------------------------------|
| id_conversacion  | str  | Identificador de la conversación     |
| id_emisor        | str  | ID del perfil que envió el mensaje   |
| contenido        | str  | Texto del mensaje                    |
| fecha_envio      | str  | Fecha y hora del envío               |
| leido            | bool | Si el mensaje fue leído              |

---

## Endpoints

### 🧑 Perfiles `/perfiles`

| Método | Endpoint                        | Descripción                        |
|--------|---------------------------------|------------------------------------|
| POST   | `/perfiles/`                    | Crear un perfil                    |
| GET    | `/perfiles/`                    | Listar todos los perfiles          |
| GET    | `/perfiles/{id}`                | Consultar un perfil por ID         |
| PUT    | `/perfiles/{id}`                | Actualizar un perfil               |
| DELETE | `/perfiles/{id}`                | Eliminar un perfil                 |
| GET    | `/perfiles/buscar/edad?edad_min=18&edad_max=30` | Buscar perfiles por rango de edad |
| GET    | `/perfiles/buscar/ciudad?ciudad=Bogotá`         | Buscar perfiles por ciudad        |
| GET    | `/perfiles/buscar/interes?interes=música`       | Buscar perfiles por interés       |

### 💞 Matches `/matches`

| Método | Endpoint                          | Descripción                          |
|--------|-----------------------------------|--------------------------------------|
| POST   | `/matches/`                       | Crear un match                       |
| GET    | `/matches/`                       | Listar todos los matches             |
| GET    | `/matches/{id}`                   | Consultar un match por ID            |
| PUT    | `/matches/{id}`                   | Actualizar un match                  |
| DELETE | `/matches/{id}`                   | Eliminar un match                    |
| GET    | `/matches/activos`                | Listar matches activos               |
| GET    | `/matches/buscar?id_perfil=...`   | Buscar matches de un perfil          |

### 💬 Mensajes `/mensajes`

| Método | Endpoint                                          | Descripción                             |
|--------|---------------------------------------------------|-----------------------------------------|
| POST   | `/mensajes/`                                      | Crear un mensaje                        |
| GET    | `/mensajes/`                                      | Listar todos los mensajes               |
| GET    | `/mensajes/{id}`                                  | Consultar un mensaje por ID             |
| PUT    | `/mensajes/{id}`                                  | Actualizar un mensaje                   |
| DELETE | `/mensajes/{id}`                                  | Eliminar un mensaje                     |
| GET    | `/mensajes/buscar?id_conversacion=conv_001`       | Buscar mensajes por conversación        |
| GET    | `/mensajes/no-leidos?id_conversacion=conv_001`    | Mensajes no leídos de una conversación  |

---

## Uso de Redis (Bonus)

Redis puede integrarse para cachear consultas frecuentes como:
- Perfiles activos por ciudad (evita consultar MongoDB en cada petición)
- Matches activos de un perfil
- Mensajes recientes de una conversación

Esto reduce la carga en la base de datos para endpoints de alta frecuencia.

---

## Estructura del proyecto

```
app_citas/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   ├── perfil_model.py
│   │   ├── match_model.py
│   │   └── mensaje_model.py
│   ├── schemas/
│   │   ├── perfil_schema.py
│   │   ├── match_schema.py
│   │   └── mensaje_schema.py
│   ├── routes/
│   │   ├── perfil_routes.py
│   │   ├── match_routes.py
│   │   └── mensaje_routes.py
│   └── services/
│       ├── perfil_service.py
│       ├── match_service.py
│       └── mensaje_service.py
├── .env.example
├── requirements.txt
└── README.md
```
