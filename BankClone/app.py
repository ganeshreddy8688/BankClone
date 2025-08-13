from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = 'ASDFG@123'

DATA_FILE = "customers.json"

# Load existing customers
if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r") as f:
        customers = json.load(f)
else:
    customers = []

# Demo login credentials (Change for your needs)
USERNAME = 'sunny733'
PASSWORD = 'sunny733'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == USERNAME and password == PASSWORD:
            session['user'] = username
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error="Invalid username or password")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("index.html", customers=customers)

@app.route('/add_customer', methods=['POST'])
def add_customer():
    if 'user' not in session:
        return jsonify({"message": "Unauthorized"}), 401

    data = request.get_json()
    customers.append(data)

    with open(DATA_FILE, "w") as f:
        json.dump(customers, f, indent=4)

    return jsonify({"message": "Customer added successfully!"})

if __name__ == "__main__":
    app.run(debug=True)
