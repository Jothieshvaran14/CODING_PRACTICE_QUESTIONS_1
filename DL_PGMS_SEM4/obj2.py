import numpy as np
import cv2
import matplotlib.pyplot as plt
from tensorflow.keras import layers, Model, Input
from tensorflow.keras.optimizers import Adam

# Load and preprocess image
img = cv2.imread('C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\sb.jpg')  # <-- Replace with your image path
img = cv2.resize(img, (128, 128))
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
X = img_rgb / 255.0
X = np.expand_dims(X, axis=0)

# Manually label bounding box [x, y, width, height] (normalized values)
# Example: object is at (30, 40), width=40, height=30 in 128x128 image
bbox = np.array([[30/128, 40/128, 40/128, 30/128]])
label = np.array([[1]])  # 1 means object present

# Define CNN model
input_img = Input(shape=(128, 128, 3))
x = layers.Conv2D(16, (3,3), activation='relu')(input_img)
x = layers.MaxPooling2D()(x)
x = layers.Conv2D(32, (3,3), activation='relu')(x)
x = layers.MaxPooling2D()(x)
x = layers.Flatten()(x)

class_output = layers.Dense(1, activation='sigmoid', name='class')(x)
bbox_output = layers.Dense(4, activation='sigmoid', name='bbox')(x)

model = Model(inputs=input_img, outputs=[class_output, bbox_output])
model.compile(optimizer=Adam(0.001),
              loss={'class': 'binary_crossentropy', 'bbox': 'mse'})

# Train the model (on single image for demo)
model.fit(X, {'class': label, 'bbox': bbox}, epochs=100, verbose=0)

# Predict on the same image
pred_class, pred_box = model.predict(X)
pred_class = pred_class[0][0]
pred_box = pred_box[0]

# Convert normalized box back to pixels
x, y, w, h = pred_box * 128
x, y, w, h = int(x), int(y), int(w), int(h)

# Draw predicted box
img_result = img_rgb.copy()
cv2.rectangle(img_result, (x, y), (x+w, y+h), (0, 255, 0), 2)

plt.imshow(img_result)
plt.title(f"Prediction: {'Object' if pred_class > 0.5 else 'No Object'} ({pred_class:.2f})")
plt.axis('off')
plt.show()

