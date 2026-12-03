import sqlite3

con = sqlite3.connect("students.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")
con.commit()


def add_student():
    sid = int(input("Enter student ID: "))
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")

    cur.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (sid, name, age, course)
    )
    con.commit()
    print("Student added successfully!")


def view_students():
    cur.execute("SELECT * FROM students")
    for student in cur.fetchall():
        print(student)


def search_student():
    sid = int(input("Enter student ID: "))

    cur.execute("SELECT * FROM students WHERE id=?", (sid,))
    print(cur.fetchone())


def update_student():
    sid = int(input("Enter student ID: "))
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")

    cur.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, sid)
    )
    con.commit()
    print("Student updated!")


def delete_student():
    sid = int(input("Enter student ID: "))

    cur.execute("DELETE FROM students WHERE id=?", (sid,))
    con.commit()
    print("Student deleted!")


while True:
    print("""
1. Add student
2. View students
3. Search student
4. Update student
5. Delete student
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        break
    else:
        print("Invalid choice!")

con.close()
