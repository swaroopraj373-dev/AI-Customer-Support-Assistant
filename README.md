\# AI Customer Support Assistant



AI Customer Support Assistant is a Python based chatbot that helps users with common customer support questions.



\## Features



\* Customer support chatbot

\* FAQ based responses

\* NLTK text preprocessing

\* Contextual responses

\* SQLite chat history

\* Chat history page

\* Error handling



\## Technologies



\* Python

\* Flask

\* NLTK

\* SQLite

\* HTML

\* CSS

\* JavaScript

\* Waitress



\## How to Run



Activate the virtual environment:



```text

venv\\Scripts\\activate.bat

```



Install the required packages:



```text

pip install -r requirements.txt

```



Run the application:



```text

python -m waitress --listen=127.0.0.1:5000 app:app

```



Open the application:



```text

http://127.0.0.1:5000

```



Open chat history:



```text

http://127.0.0.1:5000/history

```



\## Project Structure



```text

AI-Customer-Support-Assistant

├── app.py

├── chatbot.py

├── database.py

├── requirements.txt

├── README.md

├── .gitignore

├── data

│   └── faq.json

├── templates

│   ├── index.html

│   └── history.html

└── static

&#x20;   ├── style.css

&#x20;   └── script.js

```



\## Screenshots



\### Chatbot



<img src="./Chatbot.png" alt="AI Customer Support Assistant" width="700">



\### Chat History



<img src="./Chat-history.png" alt="Chat History" width="700">



\## Database



The application uses SQLite to store user messages, bot responses and timestamps.



\## Testing



The chatbot was tested with greetings, contextual questions and customer support questions.



\## Future Improvements



\* Improve natural language understanding

\* Add more FAQ data

\* Add user authentication

\* Improve chatbot interface



