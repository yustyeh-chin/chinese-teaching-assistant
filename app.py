import streamlit as st
import google.generativeai as genai

# -------------------------------
# 1. 頁面基本設定
# -------------------------------
st.set_page_config(
    page_title="華語教學助手｜越南語版",
    page_icon="🌿",
    layout="centered"
)

# -------------------------------
# 2. 自訂 CSS：文青風介面
# -------------------------------
st.markdown("""
<style>
html, body, [class*="css"]  {
    font-family: "Noto Sans TC", "Microsoft JhengHei", sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #f9f6f1 0%, #fdfcf9 100%);
}

.main-wrap {
    max-width: 820px;
    margin: 0 auto;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.hero-box {
    background: rgba(255,255,255,0.72);
    border: 1px solid #e8dfd3;
    border-radius: 22px;
    padding: 30px 28px 24px 28px;
    box-shadow: 0 8px 30px rgba(110, 90, 70, 0.08);
    margin-bottom: 20px;
}

.main-title {
    text-align: center;
    font-size: 2.2rem;
    font-weight: 700;
    color: #5f5348;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.sub-title {
    text-align: center;
    font-size: 1.03rem;
    color: #8b7d71;
    line-height: 1.8;
    margin-bottom: 0.8rem;
}

.soft-note {
    text-align: center;
    font-size: 0.93rem;
    color: #9b8d81;
    margin-top: 0.2rem;
}

.block-card {
    background: rgba(255,255,255,0.88);
    border: 1px solid #eee4d8;
    border-radius: 20px;
    padding: 20px 20px 16px 20px;
    box-shadow: 0 6px 18px rgba(110, 90, 70, 0.06);
    margin-top: 10px;
    margin-bottom: 18px;
}

.section-title {
    font-size: 1rem;
    font-weight: 700;
    color: #6c5d51;
    margin-bottom: 10px;
}

.result-container {
    background: #fffdfa;
    border: 1px solid #ece3d8;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 8px 24px rgba(110, 90, 70, 0.08);
    margin-top: 22px;
    line-height: 1.9;
    color: #4f463f;
}

.category-header {
    background: #f3eadf;
    color: #66584d;
    border-left: 5px solid #c7b39a;
    padding: 10px 14px;
    border-radius: 10px;
    margin-top: 18px;
    margin-bottom: 10px;
    font-weight: 700;
}

.pinyin {
    color: #8b7d71;
    font-style: italic;
}

.footer-text {
    text-align: center;
    color: #9a8d82;
    font-size: 0.92rem;
    margin-top: 18px;
    margin-bottom: 8px;
}

div.stButton > button {
    width: 100%;
    border-radius: 14px;
    border: 1px solid #d7c6b4;
    background: linear-gradient(180deg, #f4e9dc 0%, #eadbc9 100%);
    color: #5a4d43;
    font-weight: 700;
    padding: 0.7rem 1rem;
    font-size: 1rem;
}

div.stButton > button:hover {
    border: 1px solid #c9b29d;
    color: #4d4138;
}

.stTextInput > div > div > input {
    border-radius: 14px;
    border: 1px solid #ddcfbf;
    background-color: #fffdfa;
}

.stTextArea textarea {
    border-radius: 14px;
    border: 1px solid #ddcfbf;
    background-color: #fffdfa;
}

hr {
    border: none;
    border-top: 1px solid #e8dfd5;
    margin-top: 2rem;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# 3. 標題區
# -------------------------------
st.markdown('<div class="main-wrap">', unsafe_allow_html=True)

st.markdown("""
<div class="hero-box">
    <div class="main-title">華語教學助手</div>
    <div class="sub-title">
        給越南學生的溫柔語法課・詞彙課・例句課<br>
        輸入一個詞語、句型或語法點，系統會自動生成教學材料
    </div>
    <div class="soft-note">適合備課、課堂講解、補充講義使用 🌿</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# 4. API Key 設定區
# -------------------------------
st.markdown('<div class="block-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">🔑 第一步：輸入 Google Gemini API Key</div>', unsafe_allow_html=True)

api_key = st.text_input(
    "AIzaSyDcDzuHTBESC0stxIGhAQ1BzU1HDghaNYc",
    type="password",
    placeholder="例如：AIzaSy......"
)

st.markdown(
    "<div style='color:#9b8d81; font-size:0.92rem;'>"
    "為了安全，建議不要把 API Key 直接寫死在程式碼裡，改用這裡輸入即可。"
    "</div>",
    unsafe_allow_html=True
)
st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# 5. 輸入教學內容
# -------------------------------
st.markdown('<div class="block-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">🪶 第二步：輸入今天想教的內容</div>', unsafe_allow_html=True)

teacher_input = st.text_input(
    "老師，今天想教什麼？",
    placeholder="例如：把字句、不但……而且……、雖然……但是……、終於、差點"
)

extra_style = st.text_area(
    "可選填：你希望教學材料偏重什麼？",
    placeholder="例如：請多給生活化例句／適合初級學生／解釋用字簡單一些",
    height=90
)

col1, col2, col3 = st.columns([2, 3, 2])
with col2:
    submit_button = st.button("開始生成教學材料")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# 6. Gemini 模型函式
# -------------------------------
def get_teaching_content(user_input, extra_style_text, api_key_value):
    genai.configure(api_key=api_key_value)
    model = genai.GenerativeModel("gemini-3-flash-preview")

    prompt = f"""
你是一位資深華語教師，專長是向越南學生教授中文。
請針對以下教學內容，產出適合老師直接使用的教材。

【教學主題】
{user_input}

【額外要求】
{extra_style_text if extra_style_text.strip() else "無"}

【請務必遵守以下要求】
1. 教學對象是越南學生。
2. 內容要清楚、自然、實用，適合教學使用。
3. 中文解釋要簡單明白。
4. 重要詞語或句型要附上越南文翻譯。
5. 例句要生活化、自然，不要太書面。
6. 拼音請標示正確。
7. 請直接輸出結果，不要說明你是 AI，也不要加入額外前言。

【請嚴格依照以下格式輸出】

<div class="category-header">📖 詞彙／語法翻譯</div>
[請提供精確的越南文翻譯]

<div class="category-header">📝 用法解釋</div>
[請用簡單中文說明，並輔以越南文對照]

<div class="category-header">🌿 教學提醒</div>
[請說明這個詞語或句型在教學時要提醒學生注意什麼，可列 2～4 點]

<div class="category-header">💬 教學例句</div>
1. **中文例句**
   <span class="pinyin">pinyin</span>
   *越南文翻譯*

2. **中文例句**
   <span class="pinyin">pinyin</span>
   *越南文翻譯*

3. **中文例句**
   <span class="pinyin">pinyin</span>
   *越南文翻譯*
"""
    response = model.generate_content(prompt)
    return response.text

# -------------------------------
# 7. 生成結果
# -------------------------------
if submit_button:
    if not api_key.strip():
        st.warning("請先輸入 Google Gemini API Key。")
    elif not teacher_input.strip():
        st.warning("請先輸入想教的內容喔。")
    else:
        try:
            with st.spinner("正在為您準備教學內容……🌱"):
                result = get_teaching_content(teacher_input, extra_style, api_key)

            st.markdown('<div class="result-container">', unsafe_allow_html=True)
            st.markdown(result, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        except Exception as e:
            st.error("生成失敗，請檢查 API Key 是否有效，或稍後再試。")
            st.code(str(e))

# -------------------------------
# 8. 頁尾
# -------------------------------
st.markdown("---")
st.markdown('<div class="footer-text">教學相長，靜心致遠。</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)