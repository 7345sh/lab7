import sqlite3


# Вывод списка студентов
def print_students(cursor):
    cursor.execute("SELECT * FROM students ORDER BY id")

    for student in cursor.fetchall():
        print(f"ID: {student[0]}, Имя: {student[1]}, Возраст: {student[2]}")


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

    print("До удаления:")
    print_students(cursor)

    # Удаление с условием
    cursor.execute(
        "DELETE FROM students WHERE age < 20"
    )

    conn.commit()

    print("Удалены записи о студентах младше 20")

    print("После удаления:")
    print_students(cursor)

    conn.close()


if __name__ == "__main__":
    main()
