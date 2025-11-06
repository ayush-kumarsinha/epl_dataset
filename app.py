from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd
import os
import random

app = Flask(__name__)

# Path to your dataset
DATA_CSV = os.path.join('dataset', 'your_data.csv')

def get_team_list():
    """
    Read dataset and return sorted unique team names from HomeTeam and AwayTeam columns.
    """
    if not os.path.exists(DATA_CSV):
        return sorted([
            "Arsenal","Aston Villa","Bournemouth","Brentford","Brighton",
            "Chelsea","Crystal Palace","Everton","Fulham","Leeds",
            "Leicester","Liverpool","Man City","Man United","Newcastle",
            "Nottingham Forest","Southampton","Tottenham","Wolves","West Ham"
        ])
    df = pd.read_csv(DATA_CSV, low_memory=False)
    if 'HomeTeam' in df.columns and 'AwayTeam' in df.columns:
        teams = pd.concat([df['HomeTeam'], df['AwayTeam']]).dropna().unique()
    else:
        teams = []
    return sorted([str(t).strip() for t in teams])

@app.route('/')
def home():
    teams = get_team_list()
    return render_template('index.html', teams=teams)

@app.route('/predict', methods=['POST'])
def predict():
    home_team = request.form.get('home_team')
    away_team = request.form.get('away_team')

    # --- Dummy prediction logic (replace with your actual model later) ---
    home_goals = random.randint(0, 3)
    away_goals = random.randint(0, 3)

    # Random win probabilities (for UI)
    home_win_prob = random.uniform(30, 70)
    away_win_prob = 100 - home_win_prob

    # Determine winner
    if home_goals > away_goals:
        winner = f"{home_team} Wins"
    elif away_goals > home_goals:
        winner = f"{away_team} Wins"
    else:
        winner = "Match Draw 🤝"

    # Render result page with all values
    return render_template(
        'result.html',
        home_team=home_team,
        away_team=away_team,
        winner=winner,
        home_goals=home_goals,
        away_goals=away_goals,
        home_win_prob=round(home_win_prob, 2),
        away_win_prob=round(away_win_prob, 2)
    )

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))  # Render port environment variable
    app.run(host='0.0.0.0', port=port, debug=False)
