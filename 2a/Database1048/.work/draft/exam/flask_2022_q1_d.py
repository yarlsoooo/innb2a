"""2022 Question ONE d) - Flask function with routing for the add_new_team form."""
from flask import Flask, request

app = Flask(__name__)


@app.route('/add_new_team', methods=['POST'])
def add_new_team():
    team_name = request.form.get('team_name', '').strip()

    if not team_name:
        return 'You must give a team name!'
    return "Your team's name is: " + team_name


if __name__ == '__main__':
    app.run(debug=True)
