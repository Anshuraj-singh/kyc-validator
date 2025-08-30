from deepface import DeepFace

def verify_face(id_photo_path, selfie_path):
    """
    Compare the face in the ID card with a selfie.
    Returns (bool, float): match result and similarity distance.
    """
    try:
        result = DeepFace.verify(
            img1_path=id_photo_path,
            img2_path=selfie_path,
            enforce_detection=False   # avoids crash if face not found
        )
        return result["verified"], result["distance"]
    except Exception as e:
        return False, str(e)
