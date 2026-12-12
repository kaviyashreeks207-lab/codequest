
# CodeQuest – Programming Practice and Progress Tracking Platform

#### Video Demo: https://youtu.be/fILm-tf6DJo

#### Description:

CodeQuest is a web-based programming practice and progress tracking platform developed as my Harvard CS50x 2026 Final Project. The main purpose of this project is to help students improve their programming knowledge through regular practice and track their learning progress in an organized way.

Learning programming requires patience, consistency, and practical experience. Students often face difficulties understanding programming concepts and identifying their mistakes. CodeQuest aims to make programming practice easier by providing a single platform where users can practise coding questions and monitor their progress.

The application is developed using Python, Flask, SQLite, HTML, CSS, and JavaScript. Python is used for the main programming logic, while Flask provides the web application framework. SQLite is used to store application data. HTML provides the structure of the website, CSS is used to design and style the pages, and JavaScript adds interactive functionality.

One of the main objectives of CodeQuest is to provide a simple and user-friendly learning environment. The platform includes programming practice questions and features that help users improve their coding skills. Users can work on questions, check their answers, and review their learning activities.

The platform supports programming practice in C, Python, and SQL. These languages are useful for students who are beginning their programming journey and want to strengthen their understanding of different programming concepts.

Another important part of CodeQuest is progress tracking. Tracking learning activities helps students understand their performance and identify areas where they need more practice. The application also provides a way to review previous attempts and mistakes. This encourages users to learn from incorrect answers instead of simply moving on to the next question.

The project uses SQLite as its database. SQLite is a lightweight database system that makes it suitable for this application. The database stores the information required by the platform and allows the application to retrieve and manage data efficiently.

The project is organized into different files and folders so that the code is easier to understand and maintain.

The main application file is app.py. It contains the Flask application and manages the main routes and functionality of the website.

The helpers.py file contains supporting functions used by the application. Separating helper functions from the main application makes the code more organized.

The init_db.py file is responsible for initializing the database. It helps prepare the database structure required by the application.

The seed_questions.py file is used to insert sample programming questions into the database. This makes it easier to provide practice material to users.

The requirements.txt file contains the Python packages required to run the application. It allows the necessary dependencies to be installed using pip.

The static folder contains the static resources used by the website, including CSS and JavaScript files. These resources help control the appearance and interactive behaviour of the website.

The templates folder contains the HTML templates used to display the different pages of the application. Flask uses these templates to generate the web pages shown to users.

The README.md file provides information about the project, its purpose, technologies, structure, and instructions for running the application.

To run CodeQuest locally, Python must first be installed. The project dependencies can be installed using the command pip install -r requirements.txt. After installing the required packages, the database can be initialized using the database initialization script if necessary. The Flask application can then be started by running python app.py. Once the application starts, users can open the local address displayed in the terminal in their web browser.

I chose Flask because it is a lightweight Python framework that makes it possible to build web applications without unnecessary complexity. SQLite was selected because it provides a simple way to store and manage data without requiring a separate database server. HTML, CSS, and JavaScript were used to create the frontend and connect the user interface with the backend functionality.

Developing CodeQuest helped me understand how different technologies work together to create a complete web application. Through this project, I gained practical experience in Python programming, Flask application development, database management, frontend development, and organizing a software project into separate files and folders.

I also learned the importance of testing, debugging, and improving an application during development. Working on this project helped me apply concepts learned throughout CS50x to a practical problem.

The main goal of CodeQuest is to encourage students to practise programming regularly, learn from their mistakes, and improve their problem-solving abilities. This project represents my learning journey through Harvard CS50x 2026 and my interest in developing useful software applications.

