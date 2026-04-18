from google import genai
from PIL import Image
from dotenv import load_dotenv
import os

## loading the enveroment veribles
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

## Initializing a client

Client = genai.Client(api_key=api_key)

def solution_generator(images,option) :
    pil_images = [Image.open(img) for img in images]
    prompt = f"""
    Generate a programming solutions for provided images and based on {option == "Hints" and "give just hind no any kind of code help" or "give a solutions with full code"}. must be add necessary markdown for better format.
    """

    response = Client.models.generate_content(
    model= "gemini-3-flash-preview",
    contents=[pil_images,prompt]
    )

    return response.text

