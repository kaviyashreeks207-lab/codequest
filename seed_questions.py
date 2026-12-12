
import sqlite3

db = sqlite3.connect("codequest.db")
db.execute("PRAGMA foreign_keys = ON")

questions = [
    {
        "language": "Python",
        "topic": "Loops",
        "question": "What is the output of this code?",
        "code": "for i in range(3):\n    print(i)",
        "difficulty": "Beginner",
        "explanation": "range(3) generates 0, 1, and 2.",
        "options": ["0 1 2", "1 2 3", "0 1 2 3", "Error"],
        "correct": "0 1 2"
    },
    {
        "language": "Python",
        "topic": "Lists",
        "question": "What is the output of this code?",
        "code": "numbers = [10, 20, 30]\nprint(numbers[1])",
        "difficulty": "Beginner",
        "explanation": "List indexing starts at zero, so numbers[1] is 20.",
        "options": ["10", "20", "30", "Error"],
        "correct": "20"
    },
    {
        "language": "Python",
        "topic": "Functions",
        "question": "What is the output of this code?",
        "code": "def add(a, b):\n    return a + b\n\nprint(add(4, 5))",
        "difficulty": "Beginner",
        "explanation": "The function adds 4 and 5, giving 9.",
        "options": ["20", "9", "45", "None"],
        "correct": "9"
    },
    {
        "language": "C",
        "topic": "Loops",
        "question": "What is the output of this code?",
        "code": "for (int i = 1; i <= 3; i++)\n{\n    printf(\"%d \", i);\n}",
        "difficulty": "Beginner",
        "explanation": "The loop prints 1, 2, and 3.",
        "options": ["1 2 3", "0 1 2", "1 2", "3 2 1"],
        "correct": "1 2 3"
    },
    {
        "language": "C",
        "topic": "Arrays",
        "question": "What is the output of this code?",
        "code": "int a[] = {5, 10, 15};\nprintf(\"%d\", a[2]);",
        "difficulty": "Beginner",
        "explanation": "Array indexing starts at zero, so a[2] is 15.",
        "options": ["5", "10", "15", "0"],
        "correct": "15"
    },
    {
        "language": "SQL",
        "topic": "SELECT",
        "question": "Which symbol selects all columns?",
        "code": "SELECT ______ FROM students;",
        "difficulty": "Beginner",
        "explanation": "The asterisk (*) selects all columns.",
        "options": ["ALL", "*", "COLUMNS", "SELECT ALL"],
        "correct": "*"
    }
]

for q in questions:
    existing = db.execute(
        """
        SELECT id FROM questions
        WHERE language = ? AND topic = ?
        """,
        (q["language"], q["topic"])
    ).fetchone()

    if existing:
        print("Already exists:", q["language"], q["topic"])
        continue

    cursor = db.execute(
        """
        INSERT INTO questions
        (language, topic, question_text, code_snippet, difficulty, explanation)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            q["language"],
            q["topic"],
            q["question"],
            q["code"],
            q["difficulty"],
            q["explanation"]
        )
    )

    question_id = cursor.lastrowid

    for option in q["options"]:
        db.execute(
            """
            INSERT INTO options
            (question_id, option_text, is_correct)
            VALUES (?, ?, ?)
            """,
            (question_id, option, option == q["correct"])
        )

    print("Added:", q["language"], q["topic"])

db.commit()

question_count = db.execute(
    "SELECT COUNT(*) FROM questions"
).fetchone()[0]

option_count = db.execute(
    "SELECT COUNT(*) FROM options"
).fetchone()[0]

print("--------------------------------")
print("Total Questions:", question_count)
print("Total Options:", option_count)
print("--------------------------------")

db.close()
