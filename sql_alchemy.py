from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, Session


# Базовый класс для моделей ORM
Base = declarative_base()


# Модель таблицы групп
class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    # Связь один ко многим
    students = relationship("Student", back_populates="group")


# Модель таблицы студентов
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)

    # Внешний ключ для связи с таблицей групп
    group_id = Column(Integer, ForeignKey("groups.id"), nullable=False)

    # Обратная связь: каждый студент принадлежит одной группе
    group = relationship("Group", back_populates="students")


def main():
    # Подключение к базе данных
    engine = create_engine("sqlite:///adv_task1.db")

    # Создание таблиц
    Base.metadata.create_all(engine)

    # Создание сессии для работы с базой
    with Session(engine) as session:

        # Заполнение базы данными, если таблица групп пуста
        if session.query(Group).count() == 0:
            group1 = Group(name="221141")
            group2 = Group(name="220042-11")

            # Создание студентов и распределение их по группам
            students = [
                Student(name="Анна", age=20, group=group1),
                Student(name="Иван", age=21, group=group1),
                Student(name="Мария", age=19, group=group2),
                Student(name="Алексей", age=22, group=group2)
            ]

            # Добавление объектов в сессию и сохранение изменений
            session.add_all([group1, group2] + students)
            session.commit()

        # Получение всех групп из базы данных
        groups = session.query(Group).order_by(Group.id).all()

        # Вывод групп и связанных с ними студентов
        for group in groups:
            print(f"Группа: {group.name}")

            for student in group.students:
                print(f"{student.name}, возраст: {student.age}")


if __name__ == "__main__":
    main()
