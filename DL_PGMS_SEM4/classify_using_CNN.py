import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator, load_img, img_to_array
import numpy as np

# Data loading
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)
train_gen = datagen.flow_from_directory(r'C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\cats_dogs\train', target_size=(150,150), batch_size=32, class_mode='binary', subset='training')
val_gen = datagen.flow_from_directory(r'C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\cats_dogs\test', target_size=(150,150),  batch_size=32, class_mode='binary', subset='validation')



# Model
model = tf.keras.models.Sequential([
    tf.keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(150,150,3)),
    tf.keras.layers.MaxPooling2D(2,2),
    
    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),
    
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation='relu'),  
    tf.keras.layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(train_gen, validation_data=val_gen, epochs=5)



# Prediction
img = load_img(r"C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\cats_dogs\\train\\dogs\\dog.1.jpg", target_size=(150,150))
img_array = img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)
img_array = img_array / 255.0
pred = model.predict(img_array)



print("It's a Dog" if pred[0][0] > 0.5 else "It's a Cat")

