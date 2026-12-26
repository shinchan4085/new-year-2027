
import streamlit as st

st.set_page_config(
    page_title="Happy New Year 2027",
    page_icon="🎁",
    layout="centered"
)

# Page navigation
if "page" not in st.session_state:
    st.session_state.page = "home"

# Design
st.html("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffb6cc, #e8c5ff, #ffc9d9);
}

.main .block-container {
    max-width: 800px;
    padding-top: 45px;
}

.greeting-card {
    background: white;
    border-radius: 30px;
    padding: 45px 30px;
    margin: 20px 0;
    text-align: center;
    box-shadow: 0 10px 35px #a34c7933;
    animation: appear 1s ease;
}

.greeting-title {
    color: #d94b91;
    font-size: 34px;
    font-weight: bold;
}

.gift {
    font-size: 75px;
    margin: 25px;
}

.greeting-message {
    color: #a34c79;
    font-size: 19px;
    line-height: 1.8;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(35px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.stButton button {
    background: #e75494;
    color: white;
    border-radius: 15px;
    border: none;
    padding: 15px;
    font-size: 18px;
    font-weight: bold;
}

.stButton button:hover {
    background: #c93679;
    color: white;
}

.footer {
    color: #a33c70;
    text-align: center;
}
</style>
""")

# ---------------- PAGE 1: HOME ----------------

if st.session_state.page == "home":

    st.html("""
    <div class="greeting-card">

        <div class="greeting-title">
            🎊 HAPPY NEW YEAR 2027 🎊
        </div>

        <div class="gift">🎁</div>

        <div class="greeting-message">
            A little surprise from Shin Chan
            is waiting for you...
        </div>

    </div>
    """)

    if st.button(
        "🎁 OPEN YOUR SURPRISE ❤️",
        use_container_width=True
    ):
        st.session_state.page = "surprise"
        st.rerun()

    st.html("""
    <div class="footer">
        Made with ❤️ by Shin Chan
    </div>
    """)

# ---------------- PAGE 2: SURPRISE ----------------

elif st.session_state.page == "surprise":

    st.balloons()

    st.html("""
    <div class="greeting-card">

        <div class="greeting-title">
            🎆 HAPPY NEW YEAR 2027 🎆
        </div>

        <div class="gift">❤️</div>

        <h2 style="color:#d94b91;">
            A Little Wish For You
        </h2>

        <div class="greeting-message">

            As we welcome another beautiful year,
            I just want to remind you how special you are.

            <br><br>

            May your days be filled with happiness,
            your heart with peace, and your life with
            unforgettable memories.

            <br><br>

            May every new beginning bring you closer
            to your dreams. No matter what this year
            brings, never stop smiling and believing
            in yourself.

            <br><br>

            <b>Stay happy. Stay blessed. Keep shining! ✨</b>

            <br><br>

            With lots of love ❤️

            <br><br>

            <b>— Shin Chan 🎁</b>

        </div>

    </div>
    """)

    st.snow()

    if st.button("⬅ BACK TO HOME", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()

    st.html("""
    <div class="footer">
        Made with ❤️ by Shin Chan
    </div>
    """)

