import os
from PIL import Image

folder = "dataset/PetImages"

removed = 0

for category in ["Cat", "Dog"]:
    path = os.path.join(folder, category)

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        try:
            with Image.open(file_path) as img:
                img.verify()

        except Exception:
            os.remove(file_path)
            removed += 1

print("Cleaning completed!")
print("Corrupted images removed:", removed)