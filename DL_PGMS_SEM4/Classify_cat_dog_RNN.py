import numpy as np
import cv2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from keras.models import Sequential
from keras.layers import LSTM, Dense, Reshape

train_datagen = ImageDataGenerator(rescale=1./255)
train_generator=train_datagen.flow_from_directory(r'C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\cats_dogs\train',target_size=(64,64),batch_size=32,class_mode='binary')


model=Sequential()
model.add(Reshape((64,64*3),input_shape=(64,64,3)))
model.add(LSTM(64,return_sequences=True))
model.add(LSTM(32))
model.add(Dense(128,activation='relu'))
model.add(Dense(1,activation='sigmoid'))


model.compile(optimizer='adam',loss='binary_crossentropy',metrics=['accuracy'])
model.fit(train_generator,epochs=5)



test_image=cv2.imread('C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\cats_dogs\\train\\dogs\\dog.1.jpg')
test_image=cv2.resize(test_image,(64,64))
test_image=test_image/255.0
test_image=np.expand_dims(test_image,axis=0)

result=model.predict(test_image)

if result[0][0]>0.5:
    print("Its a dog")
else:
    print("Its A cat!")
    

