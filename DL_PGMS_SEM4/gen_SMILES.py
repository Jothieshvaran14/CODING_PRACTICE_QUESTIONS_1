import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.utils import to_categorical

# Sample SMILES
data = ['CCO', 'CCN', 'CCC', 'C=O']
chars = sorted(set(''.join(data)))
c2i = {c:i for i,c in enumerate(chars)}
i2c = {i:c for c,i in c2i.items()}

X, y = [], []
for s in data:
    for i in range(len(s)-1):
        X.append([c2i[s[i]]])
        y.append(c2i[s[i+1]])
X = np.array(X).reshape(len(X), 1, 1)
y = to_categorical(y, num_classes=len(chars))

model = Sequential([
    LSTM(32, input_shape=(1,1)), 
    Dense(len(chars), activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer='adam')
model.fit(X, y, epochs=100, verbose=0)

# Generate SMILES
s = 'C'
for _ in range(10):
    p = model.predict(np.array([[[c2i[s[-1]]]]]), verbose=0)[0]
    s += i2c[np.argmax(p)]
print("Generated SMILES:", s)







































