
import sqlite3

if __name__ == '__main__':
    conn = sqlite3.connect("database_hw_7.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS Books (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT,
            Author TEXT,
            Publication_year INTEGER,
            Genre TEXT,
            Number_of_pages INTEGER,
            Number_of_copies INTEGER
        )
    """)

    conn.execute("""
        INSERT INTO Books
        (Name, Author, Publication_year, Genre, Number_of_pages, Number_of_copies)
        VALUES
        ('Цифровая крепость', 'Дэн Браун', 1998, 'Триллер', 356, 5),
        ('1984', 'Джордж Оруэлл', 1949, 'Антиутопия', 328, 4),
        ('Мастер и Маргарита', 'Михаил Булгаков', 1967, 'Роман', 480, 3),
        ('Гордость и предубеждение', 'Джейн Остин', 1813, 'Роман', 432, 2),
        ('Преступление и наказание', 'Фёдор Достоевский', 1866, 'Роман', 671, 4),
        ('Шерлок Холмс', 'Артур Конан Дойл', 1892, 'Детектив', 307, 3),
        ('Маленький принц', 'Антуан де Сент-Экзюпери', 1943, 'Сказка', 96, 6),
        ('Война и мир', 'Лев Толстой', 1869, 'Роман', 1225, 2),
        ('Три товарища', 'Эрих Мария Ремарк', 1936, 'Роман', 496, 3),
        ('Убийство в Восточном экспрессе', 'Агата Кристи', 1934, 'Детектив', 256, 5)
    """)

    conn.commit()

    result = conn.execute("SELECT * FROM Books").fetchall()

    for row in result:
        print(row)

    conn.close()