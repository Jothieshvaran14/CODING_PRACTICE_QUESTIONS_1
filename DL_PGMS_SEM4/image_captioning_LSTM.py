import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense, LSTM, Embedding, Concatenate, RepeatVector
from tensorflow.keras.utils import to_categorical

# Load MNIST
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train = x_train[:10000] / 255.0  # Normalize
y_train = y_train[:10000]
    
# Flatten and encode labels
x_train_flat = x_train.reshape((x_train.shape[0], -1))
y_train_cat = to_categorical(y_train, num_classes=10)

# Embedding: turn digits into "caption sequences"
caption_seqs = y_train.reshape(-1, 1)  # (batch, time_step=1)
caption_out = to_categorical(y_train, num_classes=10).reshape((-1, 1, 10))
# Visual sanity check
def show_sample(idx):
    plt.imshow(x_train[idx], cmap='gray')
    plt.axis('off')
    plt.show()
    print(f"It is {y_train[idx]} - Thala for a reason")
# Image encoder
img_input = Input(shape=(784,))
img_encoded = Dense(128, activation='relu')(img_input)
img_repeated = RepeatVector(1)(img_encoded)  # Repeat to match caption input time steps
# Caption decoder
caption_input = Input(shape=(1,))
embed = Embedding(input_dim=10, output_dim=10, input_length=1)(caption_input)
merged = Concatenate(axis=-1)([img_repeated, embed])
lstm = LSTM(64, return_sequences=True)(merged)
output = Dense(10, activation='softmax')(lstm)

model = Model([img_input, caption_input], output)
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
# Train
print("OUTPUT:")
model.fit([x_train_flat, caption_seqs], caption_out, epochs=3, batch_size=128)
# Predict on one test image
test_img = x_test[0] / 255.0
test_flat = test_img.reshape(1, -1)
pred = model.predict([test_flat, np.array([[0]])])
predicted_digit = np.argmax(pred[0, 0])
# Display result
plt.imshow(test_img.reshape(28, 28), cmap='gray')
plt.axis('off')
plt.show()
print(f"It is {predicted_digit} - Thala for a reason")