import numpy as np
import tensorflow as tf
from sklearn.preprocessing import MinMaxScaler

data = (np.sin(np.linspace(0, 50, 500)) + 10).reshape(-1,1)
scaler = MinMaxScaler()
data_scaled = scaler.fit_transform(data)

X = np.array([data_scaled[i:i+60] for i in range(len(data_scaled)-60)])
y = data_scaled[60:]

model = tf.keras.Sequential([
    tf.keras.layers.LSTM(50, input_shape=(60,1)),
    tf.keras.layers.Dense(1)
])
model.compile('adam', 'mse')
model.fit(X, y, epochs=5, verbose=0)

pred = model.predict(data_scaled[-60:].reshape(1,60,1))
print("Next opening stock price predicted:", scaler.inverse_transform(pred)[0][0])

