AI Customer Support Assistant

AI Customer Support Assistant is a Python based chatbot that helps users with common customer support questions.

Features

Customer support chatbot

FAQ based responses

NLTK text preprocessing

Contextual responses

SQLite chat history

Chat history page

Error handling

Technologies

Python

Flask

NLTK

SQLite

HTML

CSS

JavaScript

Waitress

How to Run

venv\\Scripts\\activate.bat

pip install -r requirements.txt

python -m waitress --listen=127.0.0.1:5000 app:app

http://127.0.0.1:5000

http://127.0.0.1:5000/history

Project Structure

app.py

chatbot.py

database.py

requirements.txt

README.md

.gitignore

data/faq.json

templates/index.html

templates/history.html

static/style.css

static/script.js

Database

The application uses SQLite to store user messages, bot responses and timestamps.

Testing

The chatbot was tested with greetings, contextual questions and customer support questions.

Future Improvements

Improve natural language understanding

Add more FAQ data

Add user authentication

Improve chatbot interface

