from app.services.replicate_service import ReplicateService

def main():

    replicate_service = ReplicateService()
    #replicate_service.colorize_image("chita.jpg")
    replicate_service.img_to_vid(
        "./backend/temp/chita_colorized.jpg", 
        "A cheetah with her cubs"
    )


if __name__ == "__main__":
    main()

