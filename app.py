
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def verify_ssn(name, ssn):
    conn = sqlite3.connect('ssn_data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees WHERE name=? AND ssn=?", (name, ssn))
    result = cursor.fetchone()
    conn.close()
    return result is not None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/verify', methods=['POST'])
def verify():
    data = request.get_json()
    name = data['name']
    ssn = data['ssn']
    if verify_ssn(name, ssn):
        return jsonify({'message': 'SSN matches the name.'})
    else:
        return jsonify({'message': 'SSN does not match the name.'})

if __name__ == '__main__':
    app.run(debug=True)
