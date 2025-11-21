import streamlit as st
import time

# ページの基本設定
st.set_page_config(page_title="仲間内クイズ大会", page_icon="❓")

# クイズのデータ（ここを自由に書き換えてください）
quiz_data = [
    {
        "question": "Pythonのロゴに使われている2色の組み合わせは？",
        "options": ["青と黄色", "赤と緑", "黒と白", "紫とオレンジ"],
        "answer": "青と黄色"
    },
    {
        "question": "パンはパンでも食べられないパンは？",
        "options": ["フライパン", "食パン", "ジャパン", "ピーターパン"],
        "answer": "フライパン"
    },
    {
        "question": "日本で一番高い山は？",
        "options": ["北岳", "富士山", "阿蘇山", "高尾山"],
        "answer": "富士山"
    }
]

# セッション状態の初期化（変数の保存）
if 'current_q' not in st.session_state:
    st.session_state.current_q = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'quiz_finished' not in st.session_state:
    st.session_state.quiz_finished = False

# タイトル表示
st.title("🏆 仲間内ミニ・クイズ大会")
st.markdown("---")

# 進行状況バーの表示
if not st.session_state.quiz_finished:
    progress = st.session_state.current_q / len(quiz_data)
    st.progress(progress)

# 回答ボタンが押されたときの処理関数
def check_answer(user_choice):
    correct_answer = quiz_data[st.session_state.current_q]['answer']
    
    if user_choice == correct_answer:
        st.session_state.score += 1
        st.success(f"正解！🎉 (答え: {correct_answer})")
    else:
        st.error(f"残念...不正解 (答え: {correct_answer})")
    
    # 少し待ってから次の問題へ（ユーザーが結果を見る時間を確保）
    time.sleep(1.5)
    
    # 次の問題へ進むか、終了するか
    if st.session_state.current_q + 1 < len(quiz_data):
        st.session_state.current_q += 1
    else:
        st.session_state.quiz_finished = True
    
    # 画面を再読み込みして次の状態へ
    st.rerun()

# メインの表示ロジック
if st.session_state.quiz_finished:
    # 結果発表画面
    st.balloons() # 風船を飛ばす演出
    st.header("結果発表！")
    st.metric(label="あなたのスコア", value=f"{st.session_state.score} / {len(quiz_data)} 点")
    
    if st.session_state.score == len(quiz_data):
        st.write("素晴らしい！全問正解です！🥇")
    elif st.session_state.score >= len(quiz_data) / 2:
        st.write("ナイスファイト！👍")
    else:
        st.write("次は頑張ろう！💪")

    # リトライボタン
    if st.button("最初からやり直す"):
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.quiz_finished = False
        st.rerun()

else:
    # 問題表示画面
    q_data = quiz_data[st.session_state.current_q]
    st.subheader(f"第 {st.session_state.current_q + 1} 問")
    st.write(q_data['question'])
    
    # 選択肢ボタンの配置
    # カラムを使ってボタンを綺麗に並べる（2列にする例）
    col1, col2 = st.columns(2)
    options = q_data['options']
    
    with col1:
        if st.button(options[0], use_container_width=True):
            check_answer(options[0])
        if st.button(options[1], use_container_width=True):
            check_answer(options[1])
    with col2:
        if st.button(options[2], use_container_width=True):
            check_answer(options[2])
        if st.button(options[3], use_container_width=True):
            check_answer(options[3])