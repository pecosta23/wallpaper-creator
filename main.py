import requests
import os

API_KEY = os.getenv("key")
API_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"

def generate_image(description, width, height):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "image/*"
    }
    data = {
        "prompt": description,
        "output_format": "png",
        "width": width,
        "height": height
    }

    print("Wait... Generating image")
    response = requests.post(API_URL, headers=headers, files={"none": ''}, data=data)

    if response.status_code == 200:
        with open("wallpaper.png", "wb") as f:
            f.write(response.content)
        print("Wallpaper saved")
    else:
        print(f"Error {response.status_code}: {response.text}")

if __name__ == "__main__":
    width = int(input("Pixels for width: "))
    height = int(input("Pixels for height: "))
    description = input("Please, describe the wallpaper: ")

    generate_image(description, width, height)
            
