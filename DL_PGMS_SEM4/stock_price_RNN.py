import numpy as np 
import pandas as pd 
from tensorflow import keras 
from sklearn.preprocessing import MinMaxScaler 

dataset = pd.read_csv("C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\Google_Stock_Price_Train.csv") 
training_data = dataset[['Open']] 
sc = MinMaxScaler(feature_range=(0,1)) 
training_data_scaled = sc.fit_transform(training_data) 
x_train = [] 
y_train = []



for i in range(60, len(training_data_scaled)): 
    x_train.append(training_data_scaled[i-60:i, 0]) 
    y_train.append(training_data_scaled[i, 0]) 
    

x_train, y_train = np.array(x_train), np.array(y_train) 
x_train = x_train.reshape(x_train.shape[0], x_train.shape[1], 1) 

model = keras.Sequential([ 
    keras.layers.LSTM(60, return_sequences=True, input_shape=(60,1)), 
    keras.layers.Dropout(0.2), 
    keras.layers.LSTM(60, return_sequences=True), 
    keras.layers.Dropout(0.2), 
    keras.layers.LSTM(60, return_sequences=True), 
    keras.layers.Dropout(0.2), 
    keras.layers.LSTM(60), 
    keras.layers.Dropout(0.2), 
    keras.layers.Dense(1) 
])



model.compile(optimizer='adam', loss='mean_squared_error') 
model.fit(x_train, y_train, batch_size=32, epochs=50) 


last_60_days = training_data_scaled[-60:] 
last_60_days = np.reshape(last_60_days, (1, 60, 1)) 


predicted_price = model.predict(last_60_days) 
price_predicted_original = sc.inverse_transform(predicted_price) 

print(f"Predicted Next Opening Price: ${price_predicted_original[0][0]:.2f}")





