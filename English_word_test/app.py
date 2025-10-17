from flask import Flask, render_template, request, send_from_directory
import pandas as pd
import random
import re
import os

app = Flask(__name__)

# 設定: データファイルパス（必要なら環境変数で上書き）
DATA_PATH = os.environ.get("EN_WORD_DATA", "/Users/kota/Docu/ここあ/Program/English_word_test/data/English_ward_data.xlsx")

# ひとまず起動時にデータを読み込む
def load_data(path=DATA_PATH):
    # pandas は拡張子で自動判別
    df = pd.read_excel(path)
    # 標準化: カラム名の空白トリム
    df.columns = [c.strip() for c in df.columns]
    return df

DF = load_data()

# ヘルパー: 例文中のターゲット単語を空所に置換
def blank_out_example(example, word):
    if not isinstance(example, str) or not isinstance(word, str):
        return example

    escaped = re.escape(word)
    pattern = re.compile(r"\b(" + escaped + r"(?:'s|s|es)?)\b", flags=re.IGNORECASE)
    replaced = pattern.sub('（　）', example)
    return replaced

# ヘルパー: 日本語訳内で見出し語意味を()にする
def parenthesize_meaning(example_jp, meaning_raw):
    if not isinstance(example_jp, str):
        return example_jp
    if not isinstance(meaning_raw, str) or meaning_raw.strip() == "":
        return example_jp

    m = re.sub(r"[\[\]【】]", "", meaning_raw).strip()
    if m == "":
        return example_jp

    idx = example_jp.find(m)
    if idx != -1:
        before = example_jp[:idx]
        after = example_jp[idx + len(m):]
        return before + f'（{m}）' + after
    else:
        return example_jp + f'（{m}）'

@app.route('/')
def index():
    levels = sorted(DF['Level'].dropna().unique())
    return render_template('index.html', levels=levels)

@app.route('/test')
def test():
    level = request.args.get('level', None)
    try:
        if level is None:
            level = sorted(DF['Level'].dropna().unique())[0]
    except Exception:
        pass

    df_level = DF[DF['Level'] == level]
    if df_level.empty:
        try:
            level_num = float(level)
            df_level = DF[DF['Level'] == level_num]
        except Exception:
            df_level = DF[DF['Level'] == str(level)]

    sample_count = min(25, len(df_level))
    sampled = df_level.sample(n=sample_count).reset_index(drop=True)

    items = []
    for idx, row in sampled.iterrows():
        word = str(row.get('見出し語', '')).strip()
        example = row.get('例文', '')
        example_jp = row.get('例文訳', '')
        meaning = row.get('見出し語意味', '')
        related = row.get('関連情報', '')

        example_blanked = blank_out_example(example, word)
        example_jp_masked = parenthesize_meaning(example_jp, meaning)

        items.append({
            'no': idx + 1,
            'word': word,
            'example': example_blanked,
            'example_jp': example_jp_masked,
            'meaning': meaning,
            'related': related,
        })

    return render_template('test.html', level=level, items=items)

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    # app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
    app.run(debug=True, host='0.0.0.0', port=5500)
