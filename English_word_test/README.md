"# kanji_test" 

https://kanji-test-uwal.onrender.com/


# English Word Test - Flask Template

## 概要
このテンプレートは、`English_ward_data.xlsx`（または CSV）を読み込んでランダムに25問を生成し、
印刷可能なA4縦のテストを作成します。

## 実行方法（ローカル）
1. Python 仮想環境を作成して有効化
2. `pip install -r requirements.txt`
3. `export EN_WORD_DATA=/path/to/English_ward_data.xlsx`（必要なら）
4. `python app.py`
5. ブラウザで `http://127.0.0.1:5000/` を開く

## Render へのデプロイ
1. このプロジェクトを GitHub に push
2. Render で新しい Web Service を作成（GitHub リポジトリを接続）
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT`