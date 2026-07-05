from app.services.replicate_service import ReplicateService

def main():

    replicate_service = ReplicateService()
    replicate_service.colorize_image("Elefante.jpg")

if __name__ == "__main__":
    main()