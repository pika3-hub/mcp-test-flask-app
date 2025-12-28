# 書籍管理Webアプリ (work004)

シンプルなFlask製の書籍管理アプリケーションです。ローカルのSQLiteに書籍情報を保存します。

セットアップと起動:

1. 仮想環境作成 (任意)

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

2. 依存パッケージインストール

```bash
pip install -r requirements.txt
```

3. アプリ起動（初回はDBが自動作成されます）

```bash
python run.py
```

ブラウザで http://127.0.0.1:5000 を開いてください。

ファイル:
- `work004/run.py`: アプリ起動スクリプト
- `work004/app/`: Flaskパッケージ（ルート、モデル、テンプレート）
