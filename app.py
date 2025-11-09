from flask import Flask, jsonify, request, render_template
import sqlite3

app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('auth/login.html')

@app.route('/register')
def register():
    return render_template('auth/register.html')

if __name__ == '__main__':
    app.run(debug=True, port=1000, host='0.0.0.0')