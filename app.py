from flask import Flask, render_template, session, redirect, url_for
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quote-secret-key"

quotes = [
    ("Believe you can and you're halfway there.", "Theodore Roosevelt"),
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("It always seems impossible until it's done.", "Nelson Mandela"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Hard work beats talent.", "Tim Notke"),
    ("Stay hungry, stay foolish.", "Steve Jobs"),
    ("The best way to predict the future is to create it.", "Abraham Lincoln"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Small steps every day lead to big changes.", "Unknown"),
    ("You are stronger than you think.", "Unknown"),
]

@app.route('/')
def index():
    quote, author = random.choice(quotes)
    time_now = datetime.now().strftime("%I:%M %p")

    if 'history' not in session:
        session['history'] = []

    history = session['history']
    history.insert(0, [quote, author, time_now])
    session['history'] = history[:5]

    return render_template('index.html', quote=quote, author=author, history=session['history'])

@app.route('/clear')
def clear():
    session.pop('history', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
