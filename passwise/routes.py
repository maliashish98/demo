from flask import render_template
from passwise import app

#Home Route
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


@app.route('/')
def login():
    return render_template('login.html')

