
# CodeQuest – Programming Practice and Progress Tracking Platform

#### Video Demo: https://youtu.be/fILm-tf6DJo

#### Description:

CodeQuest is a web-based programming practice and progress tracking platform developed as my CS50x 2026 Final Project. The main objective of this project is to help students improve their programming knowledge through regular practice, answer checking, and progress monitoring. Learning programming requires consistent practice, and students often need a simple way to identify their mistakes and understand their learning progress. CodeQuest aims to make this process easier through a single web application.

The platform provides user registration and login functionality so that users can access their learning activities. Passwords are securely hashed rather than stored as plain text. After logging in, users can access programming practice questions covering C, Python, and SQL. They can submit their answers and receive feedback through the answer-checking functionality.

One of the important features of CodeQuest is progress tracking. The platform maintains an attempt history so users can review their previous activities. It also includes a personal learning dashboard that displays learning statistics and accuracy information. The My Mistakes section helps users review questions they previously answered incorrectly. This allows students to identify areas that need more attention and encourages them to practise until they improve.

The project was developed using Python and Flask for the application backend. Flask handles the web application routes and connects the different parts of the platform. SQLite is used as the database to store application information. HTML is used to structure the web pages, CSS is used to style the interface, and JavaScript provides additional client-side functionality. These technologies were selected because they are suitable for developing a lightweight web application and allowed me to practise the concepts learned throughout CS50.

The project contains several important files. The app.py file is the main Flask application and manages the website functionality. The helpers.py file contains supporting helper functions used by the application. The init_db.py file is responsible for database initialization. The seed_questions.py file provides sample programming questions for the practice system. The requirements.txt file lists the Python packages needed to run the application. The templates directory contains the HTML templates used to display the different pages, while the static directory contains the CSS and JavaScript resources. The README.md file explains the project, its technologies, structure, and instructions for running it.

To run CodeQuest locally, Python must be installed. First, install the required packages using pip install -r requirements.txt. Then initialize the database if necessary using the database initialization script. Start the application by running python app.py. Once the Flask application starts, open the local address displayed in the terminal using a web browser.

Developing CodeQuest helped me understand how a complete web application is structured and how its different technologies work together. I gained practical experience with Python, Flask, database management using SQLite, HTML, CSS, JavaScript, and application development. I also learned how to organize a project into separate files, connect a backend to a database, handle user accounts, and create a useful interface for students.

One of the important design decisions was to combine programming practice with progress tracking instead of creating only a question-and-answer website. This makes it possible for students to practise, review their mistakes, and monitor their improvement in one platform.

CodeQuest represents my learning journey throughout CS50x and my interest in building practical software solutions. I hope this platform encourages students to practise programming consistently and become more confident in their coding skills.


