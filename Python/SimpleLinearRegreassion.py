import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
temperature=[20,25,30,35,40]
icescales=[13,21,25,35,38]
x=np.array([temperature]).T
y=np.array(icescales)
rmodel=LinearRegression()
rmodel=rmodel.fit(x,y)
rmodel_slope=rmodel.intercept_
print('Model Slop',rmodel_slope)
print('Model intercept',rmodel.intercept_)
y_predict=rmodel.predict(x)
rmse=np.sqrt(mean_squared_error(x,y_predict))
r2=rmodel.score(x,y)
print('R-squared Error',r2)
plt.scatter(temperature,icescales,marker='*',edgecolors='r')
plt.plot(temperature,y_predict,'bo')
plt.show()