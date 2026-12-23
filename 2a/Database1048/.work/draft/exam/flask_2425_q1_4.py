"""2024-25 Section A Q1.4 - Flask + sqlite3 form handler (parameterised query)."""
from flask import Flask, request
import sqlite3

app = Flask(__name__)


@app.route('/enrolled', methods=['POST'])
def enrolled():
    sid = request.form.get('sid', '').strip()
    mcode = request.form.get('mcode', '').strip()

    # both values must be provided
    if not sid or not mcode:
        return 'Student ID and Module code must be provided.'

    # students.db lives in the same directory as this source file
    con = sqlite3.connect('students.db')
    try:
        cur = con.execute(
            'SELECT 1 FROM Enrolment WHERE studentID = ? AND moduleCode = ? LIMIT 1',
            (sid, mcode),          # parameterised: no string concatenation, no SQL injection
        )
        found = cur.fetchone() is not None
    finally:
        con.close()

    if found:
        return 'Student is enrolled.'
    return 'Student not enrolled.'


if __name__ == '__main__':
    app.run(debug=True)
