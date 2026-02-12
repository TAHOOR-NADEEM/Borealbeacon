import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load data
df = pd.read_csv("model_data.csv")

X = df[['Mean', 'Median', 'Mode', 'StdDev', 'CI_Low', 'CI_High']]
y = df['Visibility']

# Train model
model = LogisticRegression()
model.fit(X, y)

# Predict on same data (or test set)
df['Predicted'] = model.predict(X)
