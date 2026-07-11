from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.services.replicate_service import ReplicateService
# Añadimos el middleware de CORS a la aplicación.
# Este middleware comprobará todas las peticiones que lleguen
# y decidirá si el navegador tiene permiso para acceder a la API.


app = FastAPI(title = 'Reviviendo Imágenes')

replicate_service = ReplicateService()
#uv run uvicorn backend.app.main:app --reload --port 8000   para iniciar el servidor y que automaticamente se reinicie al hacer cambios en el código
# uv run → Ejecuta el comando usando el entorno virtual del proyecto.
# uvicorn → Inicia el servidor ASGI.
# backend.app.main:app → Le dice dónde está tu aplicación (app dentro del archivo main.py).
# --port 8000 → Escucha en el puerto 8000.
#--reload hace que el servidor se reinicie automáticamente al detectar cambios en el código fuente. Para producción, se recomienda no usar --reload, ya que puede afectar el rendimiento y la estabilidad del servidor.
#uv run fastapi run backend/app/main.py

app.add_middleware(

    # Middleware que implementa la política CORS.
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("backend/temp", exist_ok=True)
app.mount("/temp", StaticFiles(directory="backend/temp"), name= "temp")

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/colorize")
async def colorize(file: UploadFile = File(...)):
    #1) Guardar la imagen subida por el usuario
    upload_path = f"backend/temp/{file.filename}"
    with open(upload_path, "wb") as f:
        f.write(file.file.read())
    
    #2) Llamamos al servicio de Replicate
    
    output_path = replicate_service.colorize_image(upload_path)

    #3) Devolvemos la imagen colorizada al frontend
    return {"image_url": f"/temp/{os.path.basename(output_path)}"}

@app.post("/generate_video")
async def generate_video(colorized_url: str = Form(...), prompt: str = Form(...)):
    #1) Crear ruta desde donde esta guardado el fichero
    filename = os.path.basename(colorized_url)
    upload_path = f"backend/temp/{filename}"

    #2) Llamamos al servicio de Replicate
    
    video_path= replicate_service.img_to_vid(upload_path, prompt)

    #3) Devolvemos la imagen colorizada al frontend
    return {"video_url": f"/temp/{os.path.basename(video_path)}"}