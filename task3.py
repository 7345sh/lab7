import sqlite3


def main():
    conn = sqlite3.connect("task1.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    cursor.executemany("""
        INSERT OR IGNORE INTO students (id, name, age)
        VALUES (?, ?, ?)
    """, [
        (1, "Анна", 20),
        (2, "Иван", 21),
        (3, "Мария", 19),
        (4, "Алексей", 22)
    ])

    conn.commit()

    # Запрос на выборку
    cursor.execute("SELECT * FROM students ORDER BY id")
    students = cursor.fetchall()

    print("Список студентов:")

    for student in students:
        print(f"ID: {student[0]}, Имя: {student[1]}, Возраст: {student[2]}")

    # Запрос на выборку с условием
    cursor.execute("SELECT * FROM students WHERE age >= 20 ORDER BY id")
    students = cursor.fetchall()

    print("Список студентов старше 20 лет:")

    for student in students:
        print(f"ID: {student[0]}, Имя: {student[1]}, Возраст: {student[2]}")

    conn.close()


if __name__ == "__main__":
    main()
