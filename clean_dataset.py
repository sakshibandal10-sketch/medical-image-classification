from PIL import Image
import os

# Dataset path
dataset_path = "dataset"

# Allowed image extensions
valid_extensions = [".jpg", ".jpeg", ".png"]

# Check all folders
for root, dirs, files in os.walk(dataset_path):

    for file in files:

        file_path = os.path.join(root, file)

        # Check extension
        if not file.lower().endswith(tuple(valid_extensions)):
            print(f"Deleting non-image file: {file_path}")
            os.remove(file_path)
            continue

        # Check corrupted images
        try:
            img = Image.open(file_path)
            img.verify()

        except Exception:
            print(f"Deleting corrupted image: {file_path}")
            os.remove(file_path)

print("Dataset cleaning completed!")