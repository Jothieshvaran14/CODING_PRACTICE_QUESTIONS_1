import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array

model = load_model("plant_disease_model.h5")

CLASS_NAMES = [
    "Healthy",
    "Early Blight",
    "Late Blight",
    "Leaf Rust",
    "Powdery Mildew"
]

def preprocess_image(image):
    image = cv2.resize(image, (224, 224))
    image = img_to_array(image)
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image

input_path = "leaf_sample.jpg"
image = cv2.imread(input_path)
orig = image.copy()


processed = preprocess_image(image)

pred = model.predict(processed)
class_index = np.argmax(pred)
confidence = pred[0][class_index] * 100
label = CLASS_NAMES[class_index]

print("\n--- PLANT DISEASE DETECTION ---")
print(f"Predicted Class : {label}")
print(f"Confidence      : {confidence:.2f}%\n")

cv2.putText(orig, f"{label} ({confidence:.2f}%)",
            (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
            0.9, (0, 255, 0), 2)

cv2.imshow("Plant Disease Detection", orig)
cv2.waitKey(0)
cv2.destroyAllWindows()


