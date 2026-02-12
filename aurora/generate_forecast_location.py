import pandas as pd

# Step 1: Load the CSV
df = pd.read_csv("forecast_april.csv")

# Step 2: Define the mapping function
def get_possible_location(kp):
    if kp >= 9:
        return "Oregon, Northern Spain (~35°)"
    elif kp >= 8:
        return "France, Northern US (~40°)"
    elif kp >= 7:
        return "Germany, Ontario (~45°)"
    elif kp >= 6:
        return "UK, Canada (Winnipeg) (~50°)"
    elif kp >= 5:
        return "Norway, Sweden (~55°)"
    elif kp >= 4:
        return "Finland, Alaska (~60°)"
    elif kp >= 3:
        return "Iceland, Northern Canada (~65°)"
    else:
        return "Only polar zones (~70°+)"

# Step 3: Apply it
df['Estimated_Visibility_Location'] = df['Predicted_KP'].apply(get_possible_location)

# Step 4: Save to new file
df.to_csv("forecast_with_location.csv", index=False)

print("✅ Location added. File saved as 'forecast_with_location.csv'")
