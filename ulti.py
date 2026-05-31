
# ======================================================
# CINEMATIC BIRTHDAY EXPERIENCE - SHASHIKALA 🌙
# Place beside:
#   Background image.jpg
#   the_mountain-birthday-490600 (1).mp3
# Run:
#   streamlit run ulti.py
#   streamlit run ultimate_birthday_app.py
# ======================================================

import streamlit as st
import base64
import time
import random

st.set_page_config(
    page_title="Happy Birthday Shashikala 🌙",
    page_icon="🎂",
    layout="wide"
)

# -------------------- Helpers --------------------
def b64(path):
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except:
        return ""

bg = b64("Background image.jpg")
audio = b64("the_mountain-birthday-490600 (1).mp3")

# -------------------- State --------------------
defaults = {
    "page":"welcome",
    "candle":False,
    "answers":{},
    "gift_open":False
}
for k,v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# -------------------- Styling --------------------
st.markdown(f"""
<style>
.stApp{{
{"background-image:url(data:image/jpg;base64,"+bg+");" if bg else ""}
background-size:cover;
background-position:center;
background-attachment:fixed;
}}

.overlay{{
background:rgba(0,0,0,0.58);
padding:20px;
border-radius:25px;
}}

.hero{{
text-align:center;
color:white;
}}

.title{{
font-size:85px;
font-weight:900;
animation:glow 2s infinite alternate;
}}

.subtitle{{
font-size:30px;
}}

@keyframes glow{{
from{{text-shadow:0 0 10px white;}}
to{{text-shadow:0 0 20px gold,0 0 40px gold,0 0 60px gold;}}
}}

.float{{
position:fixed;
font-size:38px;
animation:rise 14s linear infinite;
z-index:999;
}}

@keyframes rise{{
0%{{transform:translateY(110vh);}}
100%{{transform:translateY(-20vh);}}
}}

.card{{
background:rgba(255,255,255,0.12);
padding:20px;
border-radius:20px;
color:white;
backdrop-filter:blur(5px);
}}

.final{{
text-align:center;
font-size:90px;
font-weight:bold;
color:gold;
animation:glow 1s infinite alternate;
}}
</style>
""", unsafe_allow_html=True)

# floating objects
icons = ["🎈","🌙","⭐","💖","✨"]
for i in range(12):
    st.markdown(
        f"<div class='float' style='left:{random.randint(2,95)}%;animation-delay:-{i}s'>{random.choice(icons)}</div>",
        unsafe_allow_html=True
    )

# -------------------- PAGE 1 --------------------
if st.session_state.page == "welcome":

    st.markdown("""
    <div class='overlay hero'>
        <div class='title'>HI! SHASHIKALA 🌙</div>
        <div class='subtitle'>
            Welcome to your magical birthday universe ✨
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("###")

    if st.button("✨ ENTER THE MAGIC WORLD ✨", use_container_width=True):
        progress = st.progress(0)
        for i in range(100):
            progress.progress(i+1)
            time.sleep(0.01)

        st.session_state.page = "letter"
        st.rerun()

# -------------------- PAGE 2 --------------------
elif st.session_state.page == "letter":

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("## 💌 A Letter For Shashikala")

    message = [
        "Dear Shashikala...",
        "Today is not just another day...",
        "Today is a celebration of you...",
        "Your smile brightens the world...",
        "Your kindness inspires people...",
        "May this year bring joy, success and beautiful memories...",
        "And now... your birthday celebration begins! 🎂"
    ]

    area = st.empty()
    txt = ""

    for line in message:
        txt += line + "\n\n"
        area.markdown(txt)
        time.sleep(0.4)

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("🎂 Go To Birthday Cake"):
        st.session_state.page = "cake"
        st.rerun()

# -------------------- PAGE 3 --------------------
elif st.session_state.page == "cake":

    st.markdown("<h1 style='text-align:center'>🎂</h1>", unsafe_allow_html=True)

    if st.session_state.candle:
        st.markdown("<h1 style='text-align:center'>🕯️🔥</h1>", unsafe_allow_html=True)
    else:
        st.markdown("<h1 style='text-align:center'>🕯️</h1>", unsafe_allow_html=True)

    c1,c2 = st.columns(2)

    with c1:
        if st.button("🔥 LIGHT CANDLE"):
            st.session_state.candle = True
            st.rerun()

    with c2:
        if st.button("🌬️ BLOW CANDLE"):
            st.session_state.page = "questions"
            st.rerun()

# -------------------- PAGE 4 --------------------
elif st.session_state.page == "questions":

    if audio:
        st.markdown(
            f"<audio autoplay controls><source src='data:audio/mp3;base64,{audio}'></audio>",
            unsafe_allow_html=True
        )

    st.balloons()

    st.header("❤️ Birthday Questions")

    st.session_state.answers["Queen"] = st.radio(
        "Who is today's Birthday Queen?",
        ["Shashikala 👑","Shashikala 🌙","Shashikala ❤️"]
    )

    st.session_state.answers["Food"] = st.text_input("Favourite Food 🍕")
    st.session_state.answers["Place"] = st.text_input("Dream Destination ✈️")
    st.session_state.answers["Color"] = st.text_input("Favourite Colour 🎨")
    st.session_state.answers["Wish"] = st.text_input("One Wish For This Year ✨")

    if st.button("Continue ➜"):
        st.session_state.page = "gift"
        st.rerun()

# -------------------- PAGE 5 --------------------
elif st.session_state.page == "gift":

    st.header("🎁 Surprise Gift")

    if not st.session_state.gift_open:
        if st.button("🎁 OPEN GIFT"):
            st.session_state.gift_open = True
            st.rerun()

    if st.session_state.gift_open:
        st.success("💖 You are appreciated, celebrated and loved!")
        st.markdown("""
        ### 🌙 Special Message
        May every dream become reality,
        every challenge become an achievement,
        and every day bring happiness.
        """)

        if st.button("🎂 Time To Cut The Cake"):
            st.session_state.page = "cut"
            st.rerun()

# -------------------- PAGE 6 --------------------
elif st.session_state.page == "cut":

    st.header("🎂 Cake Cutting Ceremony")

    holder = st.empty()

    holder.markdown("<h1 style='text-align:center;font-size:220px'>🎂</h1>", unsafe_allow_html=True)
    time.sleep(1)

    holder.markdown("<h1 style='text-align:center;font-size:220px'>🎂🔪</h1>", unsafe_allow_html=True)
    time.sleep(1)

    holder.markdown("<h1 style='text-align:center;font-size:220px'>🍰 🍰</h1>", unsafe_allow_html=True)
    time.sleep(1)

    holder.markdown("<h1 style='text-align:center;font-size:220px'>🍰 🍰 🍰 🍰 🍰</h1>", unsafe_allow_html=True)

    st.success("Cake Cut Successfully 🎉")

    if st.button("🎆 GRAND FINALE"):
        st.session_state.page = "finale"
        st.rerun()

# -------------------- PAGE 7 --------------------
elif st.session_state.page == "finale":

    st.balloons()
    st.snow()

    st.markdown("""
    <div class='final'>
    🎉 HAPPY BIRTHDAY SHASHI 🌙🥳🎂 🎉
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📜 Birthday Memory Card")

    for k,v in st.session_state.answers.items():
        st.write(f"**{k}:** {v}")

    st.markdown("""
    ### 🌟 Birthday Wishes
    - Happiness 😊
    - Success 🚀
    - Love ❤️
    - Health 🌿
    - Endless Smiles ✨
    """)

    st.markdown("""
    ## 🌙 Thank You For Being Amazing
    May this birthday be the beginning of an incredible year.
    """)
