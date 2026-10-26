import pandas as pd
import numpy as np
import sqlite3
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense

conn = sqlite3.connect(r"C:\Users\Jothi\Desktop\CODE\DL_PGMS_SEM4\database 9 EXP.sqlite")
df = pd.read_sql("SELECT * FROM Tweets", conn)

sentiment_labels = {'positive': 2, 'neutral': 1, 'negative': 0}
df['sentiment'] = df['airline_sentiment'].map(sentiment_labels)

tokenizer = Tokenizer()

tokenizer.fit_on_texts(df['text'])
sequences = tokenizer.texts_to_sequences(df['text'])
X = pad_sequences(sequences)

model = Sequential([
    Embedding(input_dim=len(tokenizer.word_index) + 1, output_dim=32, input_length=X.shape[1]),
    LSTM(64),
    Dense(3, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(X, df['sentiment'], epochs=5)

new_review = ["This airline provides excellent service."]
new_sequence = tokenizer.texts_to_sequences(new_review)
new_padded_sequence = pad_sequences(new_sequence, maxlen=X.shape[1])

predicted_probabilities = model.predict(new_padded_sequence)
predicted_sentiment = np.argmax(predicted_probabilities)

print("Predicted sentiment:", predicted_sentiment)

