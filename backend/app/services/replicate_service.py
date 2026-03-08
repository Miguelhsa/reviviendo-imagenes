import os
from pathlib import Path
import replicate
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
loaded = load_dotenv(dotenv_path=ENV_PATH, override=True)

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
        print(output)
    
    def img_to_vid(self, imgage_path: str) -> str:
        pass