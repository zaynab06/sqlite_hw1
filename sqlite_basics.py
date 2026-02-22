import sqlite3

# Connect to SQLite (in memory for testing)
conn = sqlite3.connect(':memory:')

# this is important because foreign keys are OFF by default in SQLite
conn.execute("PRAGMA foreign_keys = ON;")

cursor = conn.cursor()

# Helper function to inspect table contents
def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 30)

    for row in rows:
        print(" | ".join(str(value) for value in row))

# Create tables
cursor.execute("""
CREATE TABLE student(
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")

cursor.execute("""
CREATE TABLE registered_courses(
    student_id INT, course_id INT,
    primary key(student_id,course_id),
    foreign key(student_id) 
    REFERENCES student(student_id))""")

cursor.execute("""
CREATE TABLE grades(
    student_id INT, course_id INT, grade INT,
    primary key(student_id,course_id),
    foreign key(student_id) 
    REFERENCES student(student_id))""")


students = [
    (1, 'Alice', 20),
    (2, 'Bob', 22),
    (3, 'Charlie',21)
    ]

courses = [
    (1,333),
    (1,331),
    (1,332),
    (2,331),
    (2,332),
    (2,333),
    (3,331),
    (3,332),
    (3,333)
]


marks=[(1,333,95), 
       (2,331,100), 
       (3,332,87), 
       (3,333,100), 
       (2,333,76), 
       (1,331,84), 
       (2,332,56), 
       (1,332,35), 
       (3,331,98) ]


cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", marks)
cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", courses)

conn.commit()

print_table(cursor, "student")

# Example SELECT query
cursor.execute("SELECT * FROM student")
print("\nResult of: SELECT * FROM student")
for row in cursor.fetchall():
    print(row)

cursor.execute('''SELECT student_id,course_id, MAX(grade) from grades GROUP  BY student_id''')
print("\nMax Grade:")
for row in cursor.fetchall():
    print(row)

cursor.execute('''SELECT student_id, AVG(grade) from grades GROUP BY student_id''')
print("\nAvg Grade:")
for row in cursor.fetchall():
    print(row)

conn.close()