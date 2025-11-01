import streamlit as st
import base64
import time

# --- PAGE SETTINGS ---
st.set_page_config(page_title="Happy Birthday 💖", page_icon="🎂", layout="centered")

# --- PAGE STYLE ---
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #ffb6c1, #ffe6f9, #ffffff);
        font-family: 'Poppins', sans-serif;
        color: #333;
        overflow-x: hidden;
    }

    /* --- Floating Sparkle Effect --- */
    @keyframes sparkle {
        0% { opacity: 0.3; transform: scale(1) translateY(0); }
        50% { opacity: 1; transform: scale(1.2) translateY(-10px); }
        100% { opacity: 0.3; transform: scale(1) translateY(0); }
    }
    .sparkle {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle at 20% 30%, rgba(255,182,193,0.2) 0%, transparent 70%),
                    radial-gradient(circle at 80% 70%, rgba(255,192,203,0.2) 0%, transparent 70%);
        animation: sparkle 6s ease-in-out infinite;
        z-index: -1;
    }

    .main-title {
        text-align: center;
        color: #ff1493;
        font-size: 70px;
        font-weight: 800;
        text-shadow: 2px 2px #ffd1dc;
        animation: glow 2s ease-in-out infinite alternate;
        margin-top: 20px;
    }
    @keyframes glow {
        from { text-shadow: 0 0 10px #ff69b4, 0 0 20px #ffb6c1; }
        to { text-shadow: 0 0 25px #ff4da6, 0 0 35px #ff66b2; }
    }

    .subtitle {
        text-align: center;
        color: #ff66b2;
        font-size: 26px;
        font-style: italic;
        margin-bottom: 30px;
    }

    .message {
        background: rgba(255, 240, 248, 0.95);
        padding: 30px;
        border-radius: 25px;
        box-shadow: 0px 0px 25px rgba(255, 182, 193, 0.5);
        font-size: 19px;
        line-height: 1.8;
        color: #333;
        transition: all 0.3s ease-in-out;
        text-align: center;
    }
    .message:hover {
        transform: scale(1.03);
        box-shadow: 0px 0px 35px rgba(255, 105, 180, 0.5);
    }

    .btn {
        display: block;
        margin: 35px auto;
        background-color: #ff69b4;
        color: white;
        font-size: 22px;
        font-weight: bold;
        padding: 18px 45px;
        border-radius: 40px;
        text-align: center;
        box-shadow: 0px 5px 20px rgba(255,105,180,0.5);
        transition: 0.4s ease;
    }
    .btn:hover {
        background-color: #ff1493;
        transform: scale(1.08);
        box-shadow: 0px 10px 25px rgba(255,105,180,0.7);
    }

    @keyframes float {
      0% { transform: translateY(0); opacity: 1; }
      100% { transform: translateY(-800px); opacity: 0; }
    }
    .hearts {
      position: fixed;
      bottom: 0;
      width: 100%;
      text-align: center;
      font-size: 30px;
      color: #ff66b2;
      animation: float 6s linear infinite;
    }
    </style>

    <div class="sparkle"></div>
    <div class="hearts">💖 💗 💞 💕 💓 💝 💘</div>
""", unsafe_allow_html=True)

# --- TITLE ---
st.markdown("<h1 class='main-title'>🎉 Happy Birthday! Amtul Aala Tooba 🎂</h1>", unsafe_allow_html=True)
st.markdown("<h3 class='subtitle'>May your day sparkle brighter than the candles on your cake ✨</h3>", unsafe_allow_html=True)

# --- IMAGE FROM YOUR FILE ---
image_path = r"c:\\Users\\PC WORLD\\Pictures\WhatsApp Image 2025-11-01 at 3.01.39 PM.jpg"

try:
    with open(image_path, "rb") as img_file:
        img_bytes = img_file.read()
        img_b64 = base64.b64encode(img_bytes).decode()
        st.markdown(
            f'<img src="data:image/jpeg;base64,{img_b64}" style="width:90%;border-radius:25px;display:block;margin:auto;box-shadow:0 0 25px rgba(255,182,193,0.6);margin-top:20px;">',
            unsafe_allow_html=True)
except Exception as e:
    st.error(f"Couldn't load your image 😢: {e}")

# --- MESSAGE ---
st.markdown("---")
st.markdown("## 💌 A Sweet Note Just for You Aala")
st.markdown("""
<div class="message">
Hey you! 🎈  
Another year of your beautiful smile, kind heart, and unforgettable laughter 🌸  
You make every ordinary moment brighter and every day a little better for people around you 💫  
I hope this year brings you peace, joy, and endless reasons to smile!  
You truly deserve all the love and happiness this world can give 💕  
Happy Birthday, my dear junior — never forget how special you are! 🥳  
</div>
""", unsafe_allow_html=True)

st.markdown("---")
st.info("“Meeting a good person is one of life’s greatest treasures.” 🌟")

# --- SURPRISE BUTTON ---
if st.button("🎁 Click for a Little Surprise!"):
    st.balloons()
    st.snow()
    st.success("💖 You deserve every bit of happiness today — enjoy your special day! ✨")

    # --- MUSIC SECTION ---
    music_path = r"c:\\Users\\PC WORLD\Downloads\\funny-happy-birthday-156940.mp3"

    try:
        with open(music_path, "rb") as f:
            data = f.read()
            b64 = base64.b64encode(data).decode()

        # 🎵 Autoplay + Loop
        audio_html = f"""
        <audio autoplay loop>
            <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
        </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)
        st.markdown("### 🎶A special Music is playing... feel the birthday vibes 💕")
    except Exception as e:
        st.error(f"Couldn't play music: {e}")

# --- FOOTER ---
st.markdown("---")
st.markdown("""
    <style>
    .glow-text {
        text-align: center;
        color: #ff1493;
        font-size: 22px;
        font-weight: bold;
        margin-top: 30px;
        text-shadow: 0 0 5px #ffb6c1, 0 0 10px #ff66b2, 0 0 20px #ff3385;
        animation: glow 1.5s ease-in-out infinite alternate;
    }
    </style>
    <p class="glow-text">💫 Made with great love — <b>Aniqa 💖</b></p>
""", unsafe_allow_html=True)
