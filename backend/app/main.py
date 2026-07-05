from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Añadimos el middleware de CORS a la aplicación.
# Este middleware comprobará todas las peticiones que lleguen
# y decidirá si el navegador tiene permiso para acceder a la API.


app = FastAPI(title = 'Reviviendo Imágenes')

#uv run uvicorn backend.app.main:app --reload --port 8000   para iniciar el servidor y que automaticamente se reinicie al hacer cambios en el código
# uv run → Ejecuta el comando usando el entorno virtual del proyecto.
# uvicorn → Inicia el servidor ASGI.
# backend.app.main:app → Le dice dónde está tu aplicación (app dentro del archivo main.py).
# --port 8000 → Escucha en el puerto 8000.
#--reload hace que el servidor se reinicie automáticamente al detectar cambios en el código fuente. Para producción, se recomienda no usar --reload, ya que puede afectar el rendimiento y la estabilidad del servidor.

app.add_middleware(

    # Middleware que implementa la política CORS.
    CORSMiddleware,

    # Lista de orígenes (dominios) que pueden acceder a la API.
    # "*" significa "cualquier origen".
    # Ejemplos de orígenes:
    #   http://localhost:3000
    #   https://midominio.com
    #
    # En desarrollo suele usarse "*".
    # En producción es recomendable indicar únicamente
    # los dominios autorizados.
    allow_origins=["*"],

    # Indica si el navegador puede enviar credenciales
    # como cookies, tokens de sesión o autenticación HTTP.
    #
    # True  -> Se permiten credenciales.
    # False -> No se permiten.
    #
    # Nota: por seguridad, en un entorno real no se debe combinar
    # allow_origins=["*"] con credenciales para un acceso abierto.
    allow_credentials=True,

    # Métodos HTTP permitidos.
    #
    # "*" significa permitir todos:
    # GET
    # POST
    # PUT
    # PATCH
    # DELETE
    # OPTIONS
    #
    # También podrías indicar solo algunos:
    # allow_methods=["GET", "POST"]
    allow_methods=["*"],

    # Cabeceras (headers) que el navegador puede enviar.
    #
    # "*" permite cualquier cabecera.
    #
    # Ejemplos:
    # Authorization
    # Content-Type
    # Accept
    # X-API-Key
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/health")
def health():
    return {"status": "ok"}