AI_Chatbot_Website
A simple Flask-based chatbot web application using predefined responses.

Project Structure
graphql
Copy
Edit
AI_Chatbot_Website/
│
├── app.py                 # Flask backend server code  
└── templates/             # HTML templates folder  
    └── index.html         # Main chat interface page  
Prerequisites
Python 3.x installed

Flask installed (pip install flask)

How to Run
Open terminal or command prompt

Navigate to the project directory:

bash
Copy
Edit
cd path/to/AI_Chatbot_Website
Install Flask if not installed:

bash
Copy
Edit
pip install flask
Run the app:

bash
Copy
Edit
python app.py
Open your browser and go to:

cpp
Copy
Edit
http://127.0.0.1:5000
How It Works
The app serves an HTML page (index.html) from the templates folder

Chat messages are sent to the Flask backend (app.py) via HTTP POST

The backend processes user input and returns predefined chatbot responses

The frontend displays the chatbot conversation dynamically
