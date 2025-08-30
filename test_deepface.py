import os
from deepface import DeepFace

# Get the folder where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Paths to images in the same folder
img1_path = os.path.join(script_dir, "image2.jpg")
img2_path = os.path.join(script_dir, "image.jpg")

# Check if files exist
print("Image 1 exists:", os.path.exists(img1_path))
print("Image 2 exists:", os.path.exists(img2_path))

if not (os.path.exists(img1_path) and os.path.exists(img2_path)):
    raise FileNotFoundError("One or both image paths are incorrect. Please check the paths.")

# Verify faces
result = DeepFace.verify(img1_path=img1_path, img2_path=img2_path)

# Print the result
print(result)




