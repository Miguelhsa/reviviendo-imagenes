import os
import replicate
from dotenv import load_dotenv

load_dotenv("backend/.env")

class ReplicateService:
    def __init__(self):
        self.client = replicate.Client(api_token=os.getenv("REPLICATE_API_TOKEN"))
    
    def colorize_img(self,image_path: str) -> str:
        image = open(image_path, "rb")
        input = {
            "image": image
        }
        output = self.client.run(
            "piddnad/ddcolor:ca494ba129e44e45f661d6ece83c4c98a9a7c774309beca01429b58fce8aa695",
            input=input
        )
        return output
    
    def img_to_vid(self, imgage_path: str) -> str:
        pass