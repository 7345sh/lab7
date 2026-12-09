import sqlite3


def main():
    conn = sqlite3.connect("task1.db")
    cursor = conn.cursor()

    # Запрос к базе
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

    print("База данных и таблица students успешно созданы.")


if __name__ == "__main__":
    main()
