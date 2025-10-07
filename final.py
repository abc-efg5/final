import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

hours = [1,2,3,4,5,6,7,8,9]
scores = [35,40,50,55,60,70,75,80,90]

data = pd.DataFrame({'Hours': hours, 'Scores': scores})
print("Dataset:\n", data)

plt.scatter(data.Hours, data.Scores, color='purple')
plt.title("Hours vs Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Scores")
plt.show()

X = data[['Hours]()]()
