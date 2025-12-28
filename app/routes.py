from flask import Blueprint, render_template, request, redirect, url_for
from . import db
from .models import Book

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    # ソート用のクエリパラメータを取得
    sort_by = request.args.get('sort_by', 'id')
    order = request.args.get('order', 'desc')
    # ページネーション用のパラメータ
    try:
        page = int(request.args.get('page', 1))
    except ValueError:
        page = 1
    try:
        per_page = int(request.args.get('per_page', 15))
    except ValueError:
        per_page = 15
    if per_page not in (15, 50, 100):
        per_page = 15

    # 許可する列名のマッピング
    col_map = {
        'id': Book.id,
        'title': Book.title,
        'author': Book.author,
        'year': Book.year,
        'read': Book.read,
    }

    col = col_map.get(sort_by, Book.id)
    query = Book.query.order_by(col.asc() if order == 'asc' else col.desc())
    # Flask-SQLAlchemy の paginate を使用
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    books = pagination.items

    return render_template('index.html', books=books, sort_by=sort_by, order=order, pagination=pagination, per_page=per_page)


@bp.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        year = request.form.get('year') or None
        book = Book(title=title, author=author, year=int(year) if year else None)
        db.session.add(book)
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('form.html', action='Add', book=None)


@bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    if request.method == 'POST':
        book.title = request.form.get('title')
        book.author = request.form.get('author')
        year = request.form.get('year') or None
        book.year = int(year) if year else None
        book.read = 'read' in request.form
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('form.html', action='Edit', book=book)


@bp.route('/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return redirect(url_for('main.index'))


@bp.route('/toggle/<int:book_id>', methods=['POST'])
def toggle_read(book_id):
    book = Book.query.get_or_404(book_id)
    book.read = not book.read
    db.session.commit()
    return redirect(url_for('main.index'))
