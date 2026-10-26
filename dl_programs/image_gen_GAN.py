import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Reshape, Flatten, Reshape
from tensorflow.keras.optimizers import Adam

(x_train, _), (_, _) = mnist.load_data()
x_train=(x_train - 127.5) / 127.5
x_train = x_train.reshape(-1,28*28)

generator=Sequential([
    Dense(128, activation='relu', input_dim=100),
    Dense(784, activation='tanh'),
    Reshape((28, 28))
])

discriminator=Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation='relu'),
    Dense(1, activation='sigmoid')
])

discriminator.compile(optimizer=Adam(0.0002), loss='binary_crossentropy', metrics=['accuracy'])

discriminator.trainable = False
gan=Sequential([generator, discriminator])
gan.compile(optimizer=Adam(0.0002), loss='binary_crossentropy')
epochs = 100
batch_size = 64

for epoch in range(epochs):
    
    idx = np.random.randint(0, x_train.shape[0], batch_size)
    real_images = x_train[idx]
    
    noise = np.random.normal(0, 1, (batch_size, 100))
    fake_images = generator.predict(noise)
    
    real_labels = np.ones((batch_size, 1))
    fake_labels = np.zeros((batch_size, 1))

    discriminator.trainable = True
    d_loss_real = discriminator.train_on_batch(real_images.reshape(-1,28,28), real_labels)
    d_loss_fake = discriminator.train_on_batch(fake_images, fake_labels)
    discriminator.trainable = False

    noise = np.random.normal(0, 1, (batch_size, 100))
    gan_loss = gan.train_on_batch(noise, np.ones((batch_size, 1)))

    if epoch % 100 == 0:
        print(f"Epoch: {epoch}, D Loss: {(d_loss_real[0]+d_loss_fake[0])/2:4f}, GAN Loss: {gan_loss:4f}")


noise = np.random.normal(0, 1, (5, 100))
samples = generator.predict(noise)

plt.figure(figsize=(10, 2))
for i in range(5):
    plt.subplot(1, 5, i+1)
    plt.imshow(samples[i], cmap='gray')
    plt.axis('off')
plt.tight_layout()
plt.show()