import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Raw data as string (you can replace this with reading from a file too)
data = """2025-04-01,1.000,0.667,0.667,0.667,1.333
2025-04-02,4.000,3.667,3.333,3.667,2.667
2025-04-03,3.667,2.667,3.667,3.333,3.667
2025-04-04,4.000,4.000,3.333,4.000,4.667
2025-04-05,5.667,5.000,4.667,4.333,4.000
2025-04-06,5.000,3.000,2.667,3.667,2.667
2025-04-07,3.333,2.667,1.667,1.667,1.667
2025-04-08,3.000,3.667,3.667,2.000,4.667
2025-04-09,4.667,3.333,4.000,4.000,3.000
2025-04-10,4.000,3.667,3.667,2.333,1.667
2025-04-11,4.000,3.000,2.000,2.333,3.000
2025-04-12,3.000,2.333,2.333,3.000,2.333
2025-04-13,4.000,3.667,2.667,2.000,3.000
2025-04-14,3.333,4.333,3.000,2.000,2.333
2025-04-15,3.333,2.000,1.333,1.000,2.000
2025-04-16,5.000,3.333,3.000,5.000,7.333
2025-04-17,3.000,3.667,1.000,0.667,3.000
2025-04-18,3.000,4.333,2.333,2.000,2.000
2025-04-19,4.000,3.333,3.333,2.333,3.000
2025-04-20,5.000,2.333,2.000,1.333,1.000
2025-04-21,4.333,4.333,5.000,4.667,5.333
2025-04-22,3.667,3.333,3.000,1.667,1.667
2025-04-23,1.000,2.333,1.667,2.667,1.667
2025-04-24,2.667,2.667,3.667,3.333,3.667
2025-04-25,1.000,0.667,0.667,1.333,1.000
2025-04-26,1.333,1.333,1.000,2.333,1.667
2025-04-27,1.000,2.333,1.000,1.000,0.667
2025-04-28,2.333,0.333,0.333,1.000,0.667
2025-04-29,0.333,1.333,2.000,1.667,1.000"""

# Convert the raw data into a list of lists
lines = data.strip().split('\n')
records = [line.split(',') for line in lines]

# Create DataFrame
df = pd.DataFrame(records, columns=["Date", "KP1", "KP2", "KP3", "KP4", "KP5"])
df.iloc[:, 1:] = df.iloc[:, 1:].astype(float)
df['Date'] = pd.to_datetime(df['Date'])
df['Mean_KP'] = df.iloc[:, 1:6].mean(axis=1)

# Plot the Mean KP values
plt.figure(figsize=(12, 6))
plt.plot(df['Date'], df['Mean_KP'], marker='o', color='green', label='Mean KP Index')
plt.title('Daily Mean KP Index - April 2025')
plt.xlabel('Date')
plt.ylabel('Mean KP Index')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()

# Save the figure
plt.savefig('static/graph.png')
print("Graph saved as static/graph.png")