import sqlite3

# Connect to database (creates if not exists)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table (fresh reset each run)
cursor.execute("DROP TABLE IF EXISTS students")
cursor.execute('''CREATE TABLE students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    roll_no TEXT,
                    marks INTEGER)''')

# Function to add student
def add_student(name, roll_no, marks):
    cursor.execute("INSERT INTO students (name, roll_no, marks) VALUES (?, ?, ?)",
                   (name, roll_no, marks))
    conn.commit()

# Function to view all students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# ---- Sample Data (10 Students) ----
sample_students = [
    ("Kavya", "101", 85),
    ("Ravi", "102", 90),
    ("Sita", "103", 78),
    ("Arjun", "104", 88),
    ("Meena", "105", 92),
    ("Rahul", "106", 80),
    ("Priya", "107", 95),
    ("Varun", "108", 70),
    ("Anjali", "109", 89),
    ("Vikram", "110", 76)
]

# Insert sample students
for student in sample_students:
    add_student(*student)

print("All Students in Database:")
view_students()

conn.close()