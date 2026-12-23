"""2023-24 Question ONE d) - Flask function validating name/age form data."""
from flask import Flask, request

app = Flask(__name__)


@app.route('/process_form', methods=['POST'])
def process_form():
    name = request.form.get('user_name', '').strip()
    age_raw = request.form.get('user_age', '').strip()

    # both fields empty -> the age cannot be converted, answer the special case first
    if not name and not age_raw:
        return 'How old are you?'

    age = int(age_raw) if age_raw else 0

    if age < 18:
        return 'You must be over 18!'
    if name:
        return 'Hello ' + name
    return 'Hello there!'


if __name__ == '__main__':
    app.run(debug=True)
