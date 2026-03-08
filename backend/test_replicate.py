from app.services.replicate_service import ReplicateService

def main():
    replicate_service = ReplicateService()
    replicate_service.colorize_img("elephant-8994442_1280 (1).png")
    #replicate_service.colorize_img("6859721e77e838b230d35bac_1288572522_10656-8.png")

if __name__ == "__main__":
    main()

