import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", (name, age, course))
    conn.commit()
    print("Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\n--- Students ---")
    for row in rows:
        print(row)

def update_student():
    sid = int(input("Enter ID to update: "))
    name = input("New Name: ")
    age = int(input("New Age: "))
    course = input("New Course: ")

    cursor.execute("UPDATE students SET name=?, age=?, course=? WHERE id=?", (name, age, course, sid))
    conn.commit()
    print("Updated successfully!")

def delete_student():
    sid = int(input("Enter ID to delete: "))
    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()
    print("Deleted successfully!")

# Menu
while True:
    print("\n1.Add  2.View  3.Update  4.Delete  5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")

conn.close()