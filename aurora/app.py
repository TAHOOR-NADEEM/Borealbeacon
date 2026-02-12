from flask import Flask, render_template
import csv
import requests
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
import requests
import csv
from flask import Flask, render_template, url_for
import pandas as pd
import matplotlib.pyplot as plt
import os
import io
import base64
from flask import Flask, render_template, url_for
from flask import Flask, render_template
import pandas as pd
from sklearn.linear_model import LogisticRegression

from flask import Flask, render_template

from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# ----------------- Home Route -----------------
@app.route('/')
def home():
    try:
        resp = requests.get("https://services.swpc.noaa.gov/json/planetary_k_index_1m.json", timeout=5)
        data = resp.json() if resp.status_code == 200 else []
        latest = data[-1] if data else {}
        kp = latest.get('k_index', '—')
        tm = latest.get('time_tag', '')
    except:
        kp, tm = '—', ''
    return render_template('index.html', kp_index=kp, time=tm)


# ----------------- KP Index (Live Stats) -----------------


import csv

@app.route('/stats')
def stats():
    df = pd.read_csv('kp_monthly_data.csv')  # This should have Date + KP1 to KP5
    data = df.to_dict(orient='records')
    kp_index = df[['KP1','KP2','KP3','KP4','KP5']].iloc[-1].mean()  # Latest average
    time = df['Date'].iloc[-1]  # Just show last date as "updated"

    return render_template('kp_stats.html', kp_index=round(kp_index, 2), time=time, data=data)



# ----------------- Aurora Forecast Route -----------------
@app.route("/forecast")
def forecast():
    df = pd.read_csv("forecast_with_location.csv")
    return render_template("forecast.html", data=df.to_dict(orient='records'))


# ----------------- About Us Route -----------------
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/solar')
def solar():
    import pandas as pd
    df = pd.read_csv('solar_data.csv')

    # group by date and calculate averages
    daily_avg = df.groupby('Date').agg({
        'Speed': 'mean',
        'Density': 'mean',
        'BZ': 'mean'
    }).reset_index()

    # round values
    daily_avg = daily_avg.round(2)

    # convert to dictionary
    data = daily_avg.to_dict(orient='records')

    return render_template('solar.html', data=data)


def classify_aurora(kp):
    if kp < 3:
        return "Low"
    elif kp < 5:
        return "Moderate"
    elif kp < 7:
        return "High"
    else:
        return "Very High"

@app.route('/analysis')
def analysis():
    df = pd.read_csv('analysis_data.csv')  # Make sure this CSV is in the root folder

    daily_stats = []

    for i, row in df.iterrows():
        kp_values = row[1:].astype(float)

        mean = round(kp_values.mean(), 2)
        median = round(kp_values.median(), 2)
        mode = round(kp_values.mode()[0], 2)
        std_dev = round(kp_values.std(), 2)

        ci_low = round(mean - 1.96 * std_dev / (len(kp_values) ** 0.5), 2)
        ci_high = round(mean + 1.96 * std_dev / (len(kp_values) ** 0.5), 2)

        aurora_chance = classify_aurora(mean)

        daily_stats.append({
            'Date': row['Date'],
            'Mean': mean,
            'Median': median,
            'Mode': mode,
            'Std Dev': std_dev,
            '95% CI': f"{ci_low} – {ci_high}",
            'Aurora Chance': aurora_chance
        })

    return render_template('analysis.html', data=daily_stats)


@app.route('/model')
def modeling():
    df = pd.read_csv("model_data.csv")

    # Add Visibility column based on Mean value
    df['Visibility'] = df['Mean'].apply(lambda x: 1 if x >= 4.5 else 0)

    # Features & Labels
    X = df[['Mean', 'Median', 'Mode', 'StdDev']]
    y = df['Visibility']

    # Train model
    model = LogisticRegression()
    model.fit(X, y)

    # Predict and attach result
    df['Predicted'] = model.predict(X)

    return render_template("model.html", data=df.to_dict(orient='records'))

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload')
def upload():
    return render_template('upload.html')  # jisme static image ka tag hoga



# ----------------- Run the App -----------------
if __name__ == '__main__':
    app.run(debug=True)
