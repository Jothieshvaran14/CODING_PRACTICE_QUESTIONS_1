import numpy as np
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input, decode_predictions
from tensorflow.keras.preprocessing.image import load_img, img_to_array

# Load pre-trained ResNet50 model + weights
model = ResNet50(weights='imagenet')

# Load and preprocess the image
img_path = (r'C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\cats_dogs\test\dogs\dog.4002.jpg')
img = load_img(img_path, target_size=(224, 224))
x = img_to_array(img)
x = np.expand_dims(x, axis=0)
x = preprocess_input(x)

# Predict the class
predictions = model.predict(x)
label = decode_predictions(predictions, top=1)[0][0]

# Display result
print(f"Predicted: {label[1]} ({label[2]*100:.2f}%)")  

