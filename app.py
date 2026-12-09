import streamlit as st

st.set_page_config(page_title="Rhoswen's Pokédex Entry", page_icon="🔴", layout="centered")

if "revealed" not in st.session_state:
    st.session_state.revealed = False

# ------------------------------------------------------------------
# EDIT YOUR CONTENT HERE. Everything below the dictionaries just displays it.
# ------------------------------------------------------------------
PROFILE = {
    "number": "#001",
    "name": "Rhoswen",
    "species": "Early-Bird Coder Pokémon",
    "types": ["Tech", "Sleepy"],
    "description": (
        "Started coding after its entrance exams and has not stopped since. "
        "Evolves a little with every project it ships. Usually found debugging "
        "at 5 AM, but can also be spotted napping in class."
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
        "name": "Alarm Clock Application",
        "desc": "Python alarm clock that takes a time from the user and plays audio when that time is reached. "
                "Uses datetime and time for tracking and pygame.mixer for playback.",
        "stack": "Python, Pygame, Datetime",
        "links": {"Source": "https://github.com/Rhoswen-void/Python-beginner-Projects/tree/main/Projects"},
    },
    {
        "name": "Hangman",
        "desc": "Terminal game that picks a random word from a tuple, validates input, and maps "
                "wrong guesses (0 to 6) to ASCII art stages using a dictionary.",
        "stack": "Python",
        "links": {"Source": "https://github.com/Rhoswen-void/Python-beginner-Projects/blob/main/Projects/hang_man_game.py"},
    },
    {
        "name": "Slot Machine and Encrypter",
        "desc": "Two small terminal projects built with the random module, including shuffle.",
        "stack": "Python",
        "links": {"Source": "https://github.com/Rhoswen-void/Python-beginner-Projects/tree/main/Projects"},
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
LEARNING = ["FastAPI", "PostgreSQL", "C++ STL", "NumPy, pandas, PyTorch (next)"]

LEETCODE_SOLVED = 15  # update before you share the link
LINKS = {
    "GitHub": "https://github.com/Rhoswen-void",
    "LinkedIn": "https://www.linkedin.com/in/rhoswen-rodrigues-14073937b/",
}
EMAIL = "rhoswen1808@gmail.com"

STAGES = [
    {
        "name": "Stage 1: Beginner (2022)",
        "desc": "Was first introduced to coding through Java at school. "
                "I didn't understand much and mostly memorised the code."
    },
    {
        "name": "Stage 2: Coding Class (2023)",
        "desc": "Joined a Java coding class, which gave me my first real taste of programming. "
                "I loved using nested loops to make patterns, and I finally started "
                "understanding why code works."
    },
    {
        "name": "Stage 3: The Academic Pressure Cooker (2024-2026)",
        "desc": "Preparing for JEE Main and Advanced left little time for coding, but it grew "
                "my love for mathematics and problem solving. Even then, I picked up basic "
                "MySQL and Python, and did well in competitive exams."
    },
    {
        "name": "Stage 4: A Fresh Start (2026-Present)",
        "desc": "After my exams, I went deeper into Python: requests, OOP from YouTube, and a few "
                "terminal projects. I also learned basic C++ and Git, and used Streamlit to build "
                "a frontend since I already knew Python. Now I'm learning FastAPI and PostgreSQL "
                "and practising problem solving. Next up: NumPy, pandas, Matplotlib, pytest and "
                "PyTorch, then C++ for contests and competitive programming."
    },
]


def type_badge(name):
    color = TYPE_COLORS.get(name, "#888888")
    return (
        f'<span style="background:{color};color:white;padding:4px 14px;'
        f'border-radius:999px;font-weight:600;font-size:0.9rem;margin-right:8px;">{name}</span>'
    )


tab_entry, tab_moves, tab_stats, tab_card, tab_stages = st.tabs(
    ["Pokédex Entry", "Moves", "Stats", "Trainer Card", "Stages"]
)

# ---------------- Entry ----------------
with tab_entry:
    col_photo, col_info = st.columns([1, 2], gap="large")

    with col_photo:
        if not st.session_state.revealed:
            st.image("silhouette.png", width="stretch")
            st.caption("Who's that Pokémon?")
            if st.button("Reveal"):
                st.session_state.revealed = True
                st.rerun()
        else:
            st.image("photo.png", width="stretch")
            st.caption("A wild Rhoswen appeared!")

    with col_info:
        st.caption(f"{PROFILE['number']}  {PROFILE['species']}")
        st.header(PROFILE["name"])
        st.markdown("".join(type_badge(t) for t in PROFILE["types"]), unsafe_allow_html=True)
        st.write("")
        st.write(PROFILE["description"])
        st.write("> **Abilities:** " + ", ".join(PROFILE["abilities"]))
        st.write(f"> **Hidden ability:** {PROFILE['hidden_ability']}")
        st.write("> **Interests:** " + ", ".join(PROFILE["Interests"]))
        st.write("> **Domains Interested In:** " + ", ".join(PROFILE["Domains Interested In"]))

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
    for item in LEARNING:
        st.write(f"- {item}")

# ---------------- Stages ----------------
with tab_stages:
    st.subheader("Stages")
    for stage in STAGES:
        st.write(f"**{stage['name']}**")
        st.write(f"> {stage['desc']}")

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