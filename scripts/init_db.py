import os
import sys

# work004 ディレクトリをパスに追加
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from run import app
from app import db


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print('DB created')
