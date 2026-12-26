
import os
from PIL import Image

source = "dataset/PetImages"
destination = "clean_dataset"

fixed = 0
removed = 0

for category in ["Cat", "Dog"]:

    input_folder = os.path.join(source, category)
    output_folder = os.path.join(destination, category)

    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):

        input_path = os.path.join(input_folder, filename)

        try:
            with Image.open(input_path) as img:
                img.load()
                img = img.convert("RGB")

                output_name = os.path.splitext(filename)[0] + ".jpg"
                output_path = os.path.join(output_folder, output_name)

                img.save(output_path, "JPEG")
                fixed += 1

        except Exception:
            removed += 1

print("Image cleaning completed!")
print("Valid images:", fixed)
print("Invalid images skipped:", removed)
