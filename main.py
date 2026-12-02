from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime # 日付変換用ライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # 接待モードの取得
    is_settai = request.form.get("is_settai", None)

    if is_settai:
        # 後出しの場合はグーとして扱う
        if hand is None:
            hand = "rock"

        # CPUは必ず負ける手を出す
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
    else:
        # 通常モード
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    is_win = False

    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)

        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

# 4. 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')

# 5. 占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    # フォームデータの取得
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday")

    try:
        # 入力不備の判定
        if not name or not birthday:
            raise ValueError

        # 日付の変換
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
        today_int = int(datetime.now().strftime("%Y%m%d"))

        # 占い結果の計算
        diff = abs(today_int - birth_int)
        number = diff * len(name)
        index = number % 5
        result_table = [5, 1, 3, 2, 4]
        result = result_table[index]

        # 結果に応じたメッセージ
        messages = {
            1: "今日は慎重に行動しましょう。",
            2: "無理せず過ごしましょう。",
            3: "穏やかな一日になりそうです。",
            4: "良いことが起こりそうです。",
            5: "最高の一日になりそうです！"
        }

        result_message = messages[result]

    except ValueError:
        result = 1
        result_message = "入力不備で占えませんでした"

    return render_template(
        "uranai_play.html",
        name=name,
        birthday=birthday,
        result=result,
        result_message=result_message
    )


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)