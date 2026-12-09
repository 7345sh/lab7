import sqlite3


def search_students(cursor, query, search_name):
    # Получение плана выполнения запроса
    print("План выполнения запроса:")

    cursor.execute(
        "EXPLAIN QUERY PLAN " + query,
        (search_name,)
    )

    for row in cursor.fetchall():
        print(row[3])

    # Выполнение поиска
    cursor.execute(query, (search_name,))

    print(f"Результаты поиска по имени '{search_name}':")

    for student in cursor.fetchall():
        print(f"ID: {student[0]}, Имя: {student[1]}, Возраст: {student[2]}")


def main():
    conn = sqlite3.connect("task1.db")
    cursor = conn.cursor()

    # Создание таблицы студентов
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    # Заполнение таблицы
    cursor.executemany("""
        INSERT OR IGNORE INTO students (id, name, age)
        VALUES (?, ?, ?)
    """, [
        (1, "Анна", 20),
        (2, "Иван", 21),
        (3, "Мария", 19),
        (4, "Алексей", 22),
    ])

    conn.commit()

    # Удаление индекса, оставшегося после предыдущего запуска
    cursor.execute("DROP INDEX IF EXISTS idx_students_name")

    # Подготовка параметризованного запроса
    search_name = "Алексей"
    query = "SELECT * FROM students WHERE name = ?"

    # Поиск без индекса
    print("Поиск до создания индекса:")
    search_students(cursor, query, search_name)

    # Создание индекса по столбцу name
    cursor.execute("""
        CREATE INDEX idx_students_name
        ON students (name)
    """)

    conn.commit()

    print("Индекс успешно создан")

    # Поиск с использованием индекса
    print("Поиск после создания индекса:")
    search_students(cursor, query, search_name)

    conn.close()


if __name__ == "__main__":
    main()
