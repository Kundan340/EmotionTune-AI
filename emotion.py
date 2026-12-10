
from deepface import DeepFace
import cv2

def detect_emotion(image_path):

    # Analyze facial emotion
    result = DeepFace.analyze(
        img_path=image_path,
        actions=['emotion'],
        enforce_detection=True
    )

    # Get the dominant emotion
    emotion = result[0]['dominant_emotion']

    return emotion


if __name__ == "__main__":

    image_path = "test.jpg"

    emotion = detect_emotion(image_path)

    print("Detected Emotion:", emotion)


