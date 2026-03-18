from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.nba.com/"
}

def get_nba_scores(date_str):
    url = "https://stats.nba.com/stats/scoreboardv2"

    params = {
        "GameDate": date_str,
        "LeagueID": "00",
        "DayOffset": 0
    }

    response = requests.get(url, headers=HEADERS, params=params)
    data = response.json()

    teams = data["resultSets"][1]["rowSet"]

    games = {}

    for t in teams:
        game_id = t[2]
        team_name = t[5]
        pts = t[21]
        is_home = t[6]

        if game_id not in games:
            games[game_id] = []

        games[game_id].append({
            "team": team_name,
            "score": pts,
            "home": is_home
        })

    results = []

    for game_id, teams in games.items():
        if len(teams) == 2:
            t1, t2 = teams

            if t1["home"] == 1:
                t1, t2 = t2, t1

            results.append({
                "away": t1["team"],
                "away_score": t1["score"],
                "home": t2["team"],
                "home_score": t2["score"]
            })

    return results


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/scores")
def api_scores():
    date = request.args.get("date")
    return jsonify(get_nba_scores(date))


if __name__ == "__main__":
    app.run()
