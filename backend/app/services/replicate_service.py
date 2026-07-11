import os 
import replicate
from dotenv import load_dotenv
import requests

load_dotenv("backend/.env")  # Cargamos las variables de entorno desde el archivo .env


class ReplicateService:


    def __init__(self):

        self.cliente = replicate.Client(

            api_token=os.getenv("REPLICATE_API_TOKEN")

        )

    def colorize_image(self, image_path: str) -> str:
        #Abrimos la imagen en modo binario para enviarla a Replicate
        image = open(image_path,"rb") #hay que escribir en binario ("rb") ya que una imagen no es texto
        input = {
            "image": image
        }
        #Llamamos al modelo de coloración y esperamos el resultado
        output = self.cliente.run(
            "piddnad/ddcolor:ca494ba129e44e45f661d6ece83c4c98a9a7c774309beca01429b58fce8aa695",
            input=input
        )
        #construimos el nombre del archivo de salida
        filename = os.path.basename(image_path).replace(".", "_colorized.")
        output_path = f"backend/temp/{filename}"
        # Toma la respuesta desde la url que devuelve replicate
        response = requests.get(str(output))
        #Guardamos la imagen colorizada en local
        with open(output_path, "wb") as f:
            f.write(response.content)
        return output_path


    def img_to_vid(self, image_path: str, prompt: str) -> str:
        #Abrimos la imagen original en modo binario para enviarla a Replicate
        image = open(image_path, "rb")
        input = {
        "first_frame_image": image,
        "prompt": prompt
        }
        # llamamos al modelo de video y esperamos el resultado
        output = self.cliente.run(
            "minimax/hailuo-2.3-fast",
            input=input
        )
        #Construimos el nombre del archivo de salida
        filename = os.path.splitext(os.path.basename(image_path))[0] + "_video.mp4"
        output_path = f"backend/temp/{filename}"

        #Descargamos el video resultante desde la URL que devuelve Replicate
        response = requests.get(str(output))

        #Guardamos el video en local
        with open(output_path, "wb") as f:
            f.write(response.content)
        
        return output_path