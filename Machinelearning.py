import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import sklearn.linear_model
import LinearRegression


mpg = pd.read_csv('mpg.csv')
mpg = mpg.dropna()
#Store revelvant columns
displacements = mpg[['diplacement']].values.reshape(-1,1)
horsepowers = mpg[['horsepower']].values.reshape(-1,1)




print(displacements)
print(horsepowers)

# Find line that matches with the data
linModel = LinearRegression()
linModel.fit(displacements, horsepowers)

# Find out the predicted values for the outputs
predictedHorsepowers = linModel.predict(displacements)

# Graph the model
plt.scatter(displacements, horsepowers)
plt.plot(displacements, predictedHorsepowers)

#
plt.show()






