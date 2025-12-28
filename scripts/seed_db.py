import os
import sys
import random

# work004 ディレクトリをパスに追加
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from run import app
from app import db
from app.models import Book


def seed(n=100):
    random.seed(42)
    books = []
    for i in range(1, n+1):
        title = f"Sample Book {i}"
        author = f"Author {random.randint(1,50)}"
        year = random.randint(1950, 2023)
        read = (i % 3 == 0)
        books.append(Book(title=title, author=author, year=year, read=read))
    with app.app_context():
        # 既存データを残したくない場合は次の行を有効化してください
        # Book.query.delete(); db.session.commit()
        db.session.bulk_save_objects(books)
        db.session.commit()
        print(f"Inserted {n} books")


if __name__ == '__main__':
    seed(100)
