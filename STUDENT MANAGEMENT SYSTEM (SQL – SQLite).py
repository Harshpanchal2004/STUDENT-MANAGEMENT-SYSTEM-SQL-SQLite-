#STUDENT MANAGEMENT SYSTEM (SQL – SQLite)
# Uses SQLite database (no installation needed)
import sqlite3

con = sqlite3.connect("students.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll INTEGER PRIMARY KEY,
    name TEXT
)
""")

def add_student():
    roll = int(input("Roll: "))
    name = input("Name: ")
    cur.execute("INSERT INTO students VALUES (?,?)", (roll, name))
    con.commit()
    print("Student added")

def view_students():
    cur.execute("SELECT * FROM students")
    for row in cur.fetchall():
        print(row)

def update_student():
    roll = int(input("Roll: "))
    name = input("New name: ")
    cur.execute("UPDATE students SET name=? WHERE roll=?", (name, roll))
    con.commit()

def delete_student():
    roll = int(input("Roll: "))
    cur.execute("DELETE FROM students WHERE roll=?", (roll,))
    con.commit()

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    ch = input("Choose: ")

    if ch == "1":
        add_student()
    elif ch == "2":
        view_students()
    elif ch == "3":
        update_student()
    elif ch == "4":
        delete_student()
    elif ch == "5":
        break

con.close()
