from flask import Flask, render_template, request
from deepface import DeepFace
import os

app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    img1_filename = None
    img2_filename = None
    if request.method == "POST":
        img1 = request.files.get("img1")
        img2 = request.files.get("img2")
        if img1 and img2:
            img1_filename = img1.filename
            img2_filename = img2.filename
            img1_path = os.path.join(UPLOAD_FOLDER, img1_filename)
            img2_path = os.path.join(UPLOAD_FOLDER, img2_filename)
            img1.save(img1_path)
            img2.save(img2_path)
            
            try:
                result = DeepFace.verify(img1_path=img1_path, img2_path=img2_path)
            except Exception as e:
                result = {"verified": False, "distance": None, "confidence": 0, "error": str(e)}
    
    return render_template(
        "index.html",
        result=result,
        img1_filename=img1_filename,
        img2_filename=img2_filename
    )

if __name__ == "__main__":
    app.run(debug=True)






