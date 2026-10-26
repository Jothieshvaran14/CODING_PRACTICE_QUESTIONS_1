!pip install scikit-surprise

from surprise import Dataset, Reader, KNNBasic 
from surprise.model_selection import train_test_split 
import pandas as pd

# Load data 
df = pd.read_csv('C:\\Users\\Jothi\\Desktop\\CODE\\DL_PGMS_SEM4\\retail_sales_dataset.csv') 

# Drop missing Qty values 
df = df.dropna(subset=['Qty']) 

# Define the reader with a rating scale (adjust if needed) 
reader = Reader(rating_scale=(0, 10)) 

# Prepare the dataset for Surprise 
data = Dataset.load_from_df(df[['Customer_id', 'Product name', 'Qty']], reader) 

# Train/test split 
trainset, testset = train_test_split(data, test_size=0.2) 

# Choose a basic collaborative filtering algorithm 
algo = KNNBasic()

# Train the model 
algo.fit(trainset) 

# Choose a user 
user_id = 7 

# Products this user has already rated 
user_products = df[df['Customer_id'] == user_id]['Product name'].unique() 

# Predict ratings for these products 
predictions = [algo.predict(user_id, product) for product in user_products] 

# Sort predictions by estimated rating 
sorted_predictions = sorted(predictions, key=lambda x: x.est, reverse=True) 

# Top 3 recommendations 
top_recommendations = [(pred.iid, pred.est) for pred in sorted_predictions[:3]] 
print(f"Top 3 recommended products for user {user_id}: {top_recommendations}")

