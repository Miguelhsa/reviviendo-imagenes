import os 
import replicate
from dotenv import load_dotenv

load_dotenv("backend/.env")  # Cargamos las variables de entorno desde el archivo .env


class ReplicateService:


    def __init__(self):

        self.cliente = replicate.Client(

            api_token=os.getenv("REPLICATE_API_TOKEN")

        )

    def colorize_image(self, image_path: str) -> str:
        image = open(image_path,"rb")
        input = {
            "image": image
        }
        output = self.cliente.run(
            "piddnad/ddcolor:ca494ba129e44e45f661d6ece83c4c98a9a7c774309beca01429b58fce8aa695",
            input=input
        )
        return output


    def img_to_vid(self, image_path: str) -> str:

        pass  