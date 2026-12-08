import os
import streamlit as st

st.set_page_config(page_title="Rhoswen's Pokédex Entry", page_icon="🔴", layout="centered")

# ------------------------------------------------------------------
# EDIT YOUR CONTENT HERE. Everything below the dictionaries just displays it.
# ------------------------------------------------------------------
PHOTO_PATH = "image.png"  # put your picture next to app.py with this name

PROFILE = {
    "number": "#001",
    "name": "Rhoswen",
    "species": "Early-Bird Coder Pokémon",
    "types": ["Tech", "Sleepy"],
    "description": (
        "Started coding after its entrance exams and has not stopped since. "
        "Evolves a little with every project it ships. Usually found debugging "
        "at 5AM in the morning, but can be spotted napping in a class too"
    ),
    "abilities": ["Quick Learner", "Problem Solving"],
    "hidden_ability": "Sleeps through alarms",
    "Interests": ["Coding", "Anime", "Music", "Science"],
    "Domains Interested In": ["Data Science", "Machine Learning", "Robotics and Embedded Systems", "Competitive Programming"],
    "college": "Dayanand Sagar College of Engineering (DSCE), Bengaluru",
    "course": "B.E. Computer Science & Engineering, 1st Year",
}

TYPE_COLORS = {"Tech": "#3B5BDB", "Sleepy": "#6D3FC0"}

MOVES = [
    {
        "name": "Pokédex Web App",
        "desc": "Looks up Pokémon by name through PokeAPI and shows official artwork and quick info. "
                "Has filtering options and colour-coded types.",
        "stack": "Python, Streamlit, Requests, PokeAPI",
        "links": {
            "Live demo": "https://app-pokedex-project-rhoswen.streamlit.app/",
            "Source": "https://github.com/Rhoswen-void/Streamlit-Pokedex-Project",
        },
    },
    {
        "name": "Hangman",
        "desc": "Terminal game that picks a random word from a tuple, validates input, and maps "
                "wrong guesses (0 to 6) to ASCII art stages using a dictionary.",
        "stack": "Python",
        "links": {},
    },
    {
        "name": "Slot Machine and Encrypter",
        "desc": "Two small terminal projects built with the random module, including shuffle.",
        "stack": "Python",
        "links": {},
    },
]

# Levels are out of 100. Be honest, you will be asked about them.
SKILLS = {
    "Python": (70, "Comfortable"),
    "Git and GitHub": (45, "Daily use"),
    "SQL (MySQL)": (30, "Basics"),
    "C++": (30, "Basic syntax, learning STL"),
    "Problem solving (DSA)": (25, "Practising on LeetCode and CodeChef"),
}
LEARNING = [" 1.FastAPI ", " 2.PostgreSQL ", " 3.C++ STL ", " | NumPy, pandas, PyTorch (next) | "]

LEETCODE_SOLVED = 15  # update before you share the link
LINKS = {
    "GitHub": "https://github.com/Rhoswen-void",
    "LinkedIn": "https://www.linkedin.com/in/rhoswen-rodrigues-14073937b/",
}
EMAIL = "rhoswen1808@gmail.com"


def type_badge(name):
    color = TYPE_COLORS.get(name, "#888888")
    return (
        f'<span style="background:{color};color:white;padding:4px 14px;'
        f'border-radius:999px;font-weight:600;font-size:0.9rem;margin-right:8px;">{name}</span>'
    )


tab_entry, tab_moves, tab_stats, tab_card = st.tabs(
    ["Pokédex Entry", "Moves", "Stats", "Trainer Card"]
)

# ---------------- Entry ----------------
with tab_entry:
    col_photo, col_info = st.columns([1, 2], gap="large")

    with col_photo:
        if os.path.exists(PHOTO_PATH):
            st.image(PHOTO_PATH, use_container_width=True)
        else:
            st.info("Add your photo as Rhoswen.png next to app.py.")

    with col_info:
        st.caption(f"{PROFILE['number']}  {PROFILE['species']}")
        st.header(PROFILE["name"])
        st.markdown("".join(type_badge(t) for t in PROFILE["types"]), unsafe_allow_html=True)
        st.write("")
        st.write(PROFILE["description"])
        st.write("**Abilities:** " + ", ".join(PROFILE["abilities"]))
        st.write(f"**Hidden ability:** {PROFILE['hidden_ability']}")
        st.write("**Interests:** " + ", ".join(PROFILE["Interests"]))
        st.write("**Domains Interested In:** " + ", ".join(PROFILE["Domains Interested In"]))

# ---------------- Moves ----------------
with tab_moves:
    st.subheader("Moves")
    for move in MOVES:
        with st.container(border=True):
            st.markdown(f"**{move['name']}**")
            st.write(move["desc"])
            st.caption(f"Built with: {move['stack']}")
            if move["links"]:
                cols = st.columns(len(move["links"]) + 2)
                for col, (label, url) in zip(cols, move["links"].items()):
                    col.link_button(label, url)

# ---------------- Stats ----------------
with tab_stats:
    st.subheader("Base stats")
    for skill, (level, note) in SKILLS.items():
        st.write(f"**{skill}**  ({note})")
        st.progress(level)
    st.subheader("Currently learning")
    st.write(", ".join(LEARNING))

# ---------------- Trainer card ----------------
with tab_card:
    st.subheader("Trainer card")
    st.write(f"**{PROFILE['college']}**")
    st.write(PROFILE["course"])
    st.caption("JEE Main: 96.3 percentile | KCET: 150/180")

    st.metric("LeetCode problems solved", LEETCODE_SOLVED)

    cols = st.columns(len(LINKS) + 1)
    for col, (label, url) in zip(cols, LINKS.items()):
        col.link_button(label, url)
    cols[-1].link_button("Email", f"mailto:{EMAIL}")