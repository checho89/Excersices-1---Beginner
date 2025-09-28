import random
import streamlit as st
import matplotlib.pyplot as plt

# --- Page setup ---
st.set_page_config(page_title="Playful Toggle Toy", page_icon="✨", layout="centered")

# --- State ---
if "light_on" not in st.session_state:
    st.session_state.light_on = False
if "score" not in st.session_state:
    st.session_state.score = 0
if "pos" not in st.session_state:
    # percentage coords inside [0,100] x [0,100]
    st.session_state.pos = {"x": 50, "y": 50}

def random_pos(pad=6):
    # keep inside padding so the dot never clips
    x = random.randint(pad, 100 - pad)
    y = random.randint(pad, 100 - pad)
    return {"x": x, "y": y}

# --- Header ---
st.markdown("## ✨ Tiny joys, big brains — flip the light & chase the dot")

# --- Controls ---
cols = st.columns([1, 1, 2])
with cols[0]:
    st.session_state.light_on = st.toggle(
        "Light", value=st.session_state.light_on, help="Turn the room light on/off"
    )
with cols[1]:
    if st.button("Move the dot"):
        st.session_state.pos = random_pos()
        st.session_state.score += 1
with cols[2]:
    st.metric("Score", st.session_state.score)

# --- Styling (background reacts to light) ---
if st.session_state.light_on:
    bg_css = """
    <style>
    .stApp { 
        background: radial-gradient(1200px 600px at 10% 10%, rgba(251,191,36,0.20), transparent 60%),
                    linear-gradient(180deg, #fffdf6, #fff);
    }
    </style>
    """
    bulb_text = "💡 It’s bright in here!"
    dot_color = "#f59e0b"  # amber-500
else:
    bg_css = """
    <style>
    .stApp { 
        background: linear-gradient(135deg, #0b1220, #020617);
    }
    </style>
    """
    bulb_text = "🌙 Shh… lights are off."
    dot_color = "#6366f1"  # indigo-500
st.markdown(bg_css, unsafe_allow_html=True)

st.caption(bulb_text)

# --- Play area (matplotlib plot) ---
fig, ax = plt.subplots(figsize=(8, 4.5))  # ~16:9
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.set_xticks([])
ax.set_yticks([])
ax.set_frame_on(False)

# draw soft background rectangle to suggest a play box
if st.session_state.light_on:
    ax.add_patch(plt.Rectangle((0, 0), 100, 100, color="#fff7ed", zorder=0))  # amber-50
else:
    ax.add_patch(plt.Rectangle((0, 0), 100, 100, color="#0f172a", zorder=0))  # slate-900

# draw the dot
ax.scatter(
    [st.session_state.pos["x"]],
    [st.session_state.pos["y"]],
    s=400,  # size
    color=dot_color,
    edgecolors="white",
    linewidths=2,
    zorder=5,
)

st.pyplot(fig, use_container_width=True)

# --- Footer phrase ---
st.markdown(
    "<div style='text-align:center; opacity:0.9; margin-top:0.5rem;'>"
    "“Play is a tiny laboratory for curiosity — every click is a new experiment.”"
    "</div>",
    unsafe_allow_html=True,
)
