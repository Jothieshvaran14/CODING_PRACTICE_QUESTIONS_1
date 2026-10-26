import pandas as pd
df=pd.read_csv('insurance.csv')
df['sex']=df['sex'].astype('category')
df['sex']=df['sex'].cat.codes
df['smoker']=df['smoker'].astype('category')
df['smoker']=df['smoker'].cat.codes
df.isnull.sum()
x=df.drop(columns='charges')
y=df['charges']
from sklearn.model_selection import train_test_split 
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,reandom_state=0)
from sklearn.linear_model import LinearRegression
lr=LinearRegression()
lr.fit(x_train,y_train)
c=lr.intercept_
m=lr.coef_
y_pred_train=lr.predict(x_train)
import matplotlib.pyplot as plt
plt.scatter(y_train,y_pred_train)
plt.xlabel("Actual Charges")
plt.ylabel("Predicted Charges")
plt.show()