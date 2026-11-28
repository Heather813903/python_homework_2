import sqlite3

# Connect to the database

def add_student(cursor, name, age, major):
    try:
        cursor.execute("INSERT INTO Students (name, age, major) VALUES (?,?,?)", (name, age, major))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_course(cursor, name, instructor):
    try:
        cursor.execute("INSERT INTO Courses (course_name, instructor_name) VALUES (?,?)", (name, instructor))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

with sqlite3.connect("../db/school.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # Insert sample data into tables
    add_student(cursor, 'Jasmine', 20, 'Computer Science')
    add_student(cursor, 'Pratik', 22, 'History')
    add_student(cursor, 'Carlos', 19, 'Biology')
    add_course(cursor, 'Math 101', 'Dr. Sanchez')
    add_course(cursor, 'English 101', 'Ms. Jones')
    add_course(cursor, 'Chemistry 101', 'Dr. Lee')

    conn.commit()
    print("Sample data inserted successfully.")

    cursor.execute("SELECT * FROM Students WHERE name = 'Jasmine'")
    result = cursor.fetchall()
    for row in result:
        print(row)
        
conn.close()