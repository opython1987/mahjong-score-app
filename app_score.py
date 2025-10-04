import streamlit as st
import random

# -------------------------------
# 点数早見表（ロン/ツモ）
# -------------------------------

# 子ロン点数表
child_ron_table = {
    30: {1: 1000, 2: 2000, 3: 3900, 4: 7700, 5: 8000},
    40: {1: 1300, 2: 2600, 3: 5200, 4: 8000, 5: 8000},
    50: {1: 1600, 2: 3200, 3: 6400, 4: 8000, 5: 8000},
    60: {1: 2000, 2: 3900, 3: 7700, 4: 8000, 5: 8000},
    70: {1: 2300, 2: 4500, 3: 8000, 4: 8000, 5: 8000},
}

# 親ロン点数表
parent_ron_table = {
    30: {1: 1500, 2: 2900, 3: 5800, 4: 11600, 5: 12000},
    40: {1: 2000, 2: 3900, 3: 7700, 4: 12000, 5: 12000},
    50: {1: 2400, 2: 4800, 3: 9600, 4: 12000, 5: 12000},
    60: {1: 2900, 2: 5800, 3: 11600, 4: 12000, 5: 12000},
    70: {1: 3400, 2: 6800, 3: 12000, 4: 12000, 5: 12000},
}

# 親ツモ（子3人が均等支払い → 表は子1人分）
parent_tsumo_table = {
    30: {1: 500, 2: 1000, 3: 2000, 4: 3900, 5: 4000},
    40: {1: 700, 2: 1300, 3: 2600, 4: 4000, 5: 4000},
    50: {1: 800, 2: 1600, 3: 3200, 4: 4000, 5: 4000},
    60: {1: 1000, 2: 2000, 3: 3900, 4: 4000, 5: 4000},
    70: {1: 1200, 2: 2300, 3: 4000, 4: 4000, 5: 4000},
}

# 子ツモ（親払い, 子払い）
child_tsumo_table = {
    30: {1: (500, 300), 2: (1000, 500), 3: (2000, 1000), 4: (3900, 2000), 5: (4000, 2000)},
    40: {1: (700, 400), 2: (1300, 700), 3: (2600, 1300), 4: (4000, 2000), 5: (4000, 2000)},
    50: {1: (800, 400), 2: (1600, 800), 3: (3200, 1600), 4: (4000, 2000), 5: (4000, 2000)},
    60: {1: (1000, 500), 2: (2000, 1000), 3: (3900, 2000), 4: (4000, 2000), 5: (4000, 2000)},
    70: {1: (1200, 600), 2: (2300, 1200), 3: (4000, 2000), 4: (4000, 2000), 5: (4000, 2000)},
}

# -------------------------------
# 出題ロジック
# -------------------------------
fus = [30, 40, 50, 60, 70]
hans = [1, 2, 3, 4, 5]
who = ["親", "子"]
agari = ["ロン", "ツモ"]

def new_question():
    return {
        "fu": random.choice(fus),
        "han": random.choice(hans),
        "who": random.choice(who),
        "how": random.choice(agari),
    }

def get_score(fu, han, who, how):
    han = min(han, 5)  # 5翻以上は満貫扱い

    if who == "子" and how == "ロン":
        return child_ron_table.get(fu, {}).get(han, 8000)

    if who == "親" and how == "ロン":
        return parent_ron_table.get(fu, {}).get(han, 12000)

    if who == "親" and how == "ツモ":
        # 子1人あたりの支払い
        return parent_tsumo_table.get(fu, {}).get(han, 4000)

    if who == "子" and how == "ツモ":
        return child_tsumo_table.get(fu, {}).get(han, (4000, 2000))

    return None

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🀄 麻雀点数計算 練習アプリ")

if "q" not in st.session_state:
    st.session_state.q = new_question()
if "feedback" not in st.session_state:
    st.session_state.feedback = ""

q = st.session_state.q
st.subheader(f"{q['fu']}符 {q['han']}翻 {q['who']} {q['how']}")

if q["who"] == "子" and q["how"] == "ツモ":
    ans_parent = st.text_input("親の支払い点数", key="ans_parent")
    ans_child = st.text_input("子1人あたりの支払い点数", key="ans_child")
else:
    ans = st.text_input("点数を入力してください", key="ans")

if st.button("判定", use_container_width=True):
    correct = get_score(q["fu"], q["han"], q["who"], q["how"])
    msg = ""

    if q["who"] == "子" and q["how"] == "ツモ":
        if isinstance(correct, tuple):
            need_p, need_c = correct
            if ans_parent.isdigit() and ans_child.isdigit():
                ok = (int(ans_parent) == need_p) and (int(ans_child) == need_c)
                if ok:
                    msg = f"✅ 正解！ 親 {need_p}点 / 子 {need_c}点"
                else:
                    msg = f"❌ 不正解。正解は 親 {need_p}点 / 子 {need_c}点"
            else:
                msg = "数字を入力してください。"
    else:
        if isinstance(correct, int):
            if ans.isdigit():
                ok = (int(ans) == correct)
                if ok:
                    msg = f"✅ 正解！ 正解は {correct}点"
                else:
                    msg = f"❌ 不正解。正解は {correct}点"
            else:
                msg = "数字を入力してください。"

    st.session_state.feedback = msg

st.write(st.session_state.feedback)

if st.button("次の問題へ", use_container_width=True, key="next_button"):
    st.session_state.q = new_question()
    st.session_state.feedback = ""
