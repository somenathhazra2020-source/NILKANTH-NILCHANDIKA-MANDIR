
# ============================================================
# HAZRA BARI VIRTUAL MANDIR
# FOUR TEMPLE PREMIUM DASHBOARD
# ============================================================

import streamlit as st
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# ------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="Hazra Bari Virtual Mandir",
    page_icon="🙏",
    layout="wide",
    initial_sidebar_state="expanded"
)

IST = ZoneInfo("Asia/Kolkata")
NOW = datetime.now(IST)
TODAY = NOW.strftime("%A")
TODAY_DATE = NOW.strftime("%d %B %Y")
CURRENT_TIME = NOW.strftime("%I:%M:%S %p")

BASE_DIR = Path(__file__).resolve().parent

# ------------------------------------------------------------
# TEMPLE CONFIGURATION
# ------------------------------------------------------------

TEMPLES = {
    "durga": {
        "name": "Maa Durga Mandir",
        "subtitle": "Jai Maa Durga",
        "image": "lord_durga.png",
        "weekday_colors": {
            "Monday": "#800020",
            "Tuesday": "#DC143C",
            "Wednesday": "#FF4500",
            "Thursday": "#B22222",
            "Friday": "#FF1493",
            "Saturday": "#8B0000",
            "Sunday": "#E32636"
        },
        "ashtami_color": "#FF0000",
        "opening": "05:15 AM",
        "closing": "10:45 PM",
        "schedule": [
            ("Mangal Aarti", "05:15 AM"),
            ("Shringar Seva", "07:00 AM"),
            ("Morning Bhog", "09:00 AM"),
            ("Rajbhog", "12:00 PM"),
            ("Sandhya Aarti", "06:30 PM"),
            ("Shayan Aarti", "10:15 PM")
        ]
    },

    "shiva": {
        "name": "Mahadev Shiva Mandir",
        "subtitle": "Om Namah Shivaya",
        "image": "lord_shiva.png",
        "weekday_colors": {
            "Monday": "#87CEFA",
            "Tuesday": "#4169E1",
            "Wednesday": "#00BFFF",
            "Thursday": "#1E90FF",
            "Friday": "#6495ED",
            "Saturday": "#00008B",
            "Sunday": "#4682B4"
        },
        "ashtami_color": "#1E90FF",
        "opening": "05:30 AM",
        "closing": "10:15 PM",
        "schedule": [
            ("Pratah Shiv Puja", "05:30 AM"),
            ("Jalabhishek", "08:00 AM"),
            ("Bilva Archana", "10:30 AM"),
            ("Madhyahna Bhog", "01:00 PM"),
            ("Sandhya Shiv Aarti", "07:00 PM"),
            ("Shayan Puja", "09:45 PM")
        ]
    },

    "ganesh": {
        "name": "Shri Ganesh Mandir",
        "subtitle": "Ganpati Bappa Morya",
        "image": "lord_ganesh.png",
        "weekday_colors": {
            "Monday": "#98FB98",
            "Tuesday": "#50C878",
            "Wednesday": "#00C853",
            "Thursday": "#9ACD32",
            "Friday": "#32CD32",
            "Saturday": "#228B22",
            "Sunday": "#7CFC00"
        },
        "ashtami_color": "#00C853",
        "opening": "06:00 AM",
        "closing": "10:30 PM",
        "schedule": [
            ("Ganesh Mangal Aarti", "06:00 AM"),
            ("Durva Archana", "08:30 AM"),
            ("Modak Bhog", "11:00 AM"),
            ("Madhyahna Aarti", "01:30 PM"),
            ("Sandhya Aarti", "07:30 PM"),
            ("Shayan Aarti", "10:00 PM")
        ]
    },

    "kartikeya": {
        "name": "Shri Kartikeya Mandir",
        "subtitle": "Jai Skanda Kumar",
        "image": "lord_kartikeya.png",
        "weekday_colors": {
            "Monday": "#FFF176",
            "Tuesday": "#FFD700",
            "Wednesday": "#F4C430",
            "Thursday": "#FFB300",
            "Friday": "#FFE066",
            "Saturday": "#DAA520",
            "Sunday": "#FFEA00"
        },
        "ashtami_color": "#FFD700",
        "opening": "06:15 AM",
        "closing": "09:45 PM",
        "schedule": [
            ("Kartikeya Mangal Aarti", "06:15 AM"),
            ("Vel Archana", "08:45 AM"),
            ("Kumara Bhog", "11:30 AM"),
            ("Madhyahna Puja", "02:00 PM"),
            ("Sandhya Aarti", "06:45 PM"),
            ("Shayan Aarti", "09:30 PM")
        ]
    }
}

# ------------------------------------------------------------
# CUSTOM CSS
# ------------------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(145deg, #fff8e8, #fff1d2);
}

.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 900;
    color: #9b3d00;
    padding: 12px;
}

.subtitle {
    text-align: center;
    color: #754000;
    font-size: 17px;
}

.temple-card {
    padding: 22px;
    border-radius: 20px;
    text-align: center;
    margin: 10px 0 20px 0;
    box-shadow: 0 5px 18px rgba(0,0,0,0.15);
}

.temple-card h2 {
    color: #171717;
    font-size: 27px;
}

.temple-card p {
    color: #222222;
    font-size: 16px;
    font-weight: 600;
}

.section-heading {
    color: #873c00;
    font-size: 23px;
    font-weight: bold;
    margin-top: 20px;
}

.schedule-item {
    background: rgba(255,255,255,0.85);
    padding: 12px;
    margin: 7px 0;
    border-radius: 10px;
    color: #333333;
    border-left: 5px solid #d88b19;
    font-size: 15px;
}

.footer {
    text-align: center;
    color: #995000;
    padding: 25px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------
# THEME ENGINE
# ------------------------------------------------------------

def get_theme(temple_id, is_ashtami):

    temple = TEMPLES[temple_id]

    if is_ashtami:
        return temple["ashtami_color"]

    return temple["weekday_colors"][TODAY]


# ------------------------------------------------------------
# TEMPLE DISPLAY FUNCTION
# ------------------------------------------------------------

def display_temple(temple_id, is_ashtami):

    temple = TEMPLES[temple_id]

    theme = get_theme(temple_id, is_ashtami)

    st.markdown(
        f"""
        <div class="temple-card"
             style="background:{theme};">
            <h2>{temple['name']}</h2>
            <p>{temple['subtitle']}</p>
            <p>Opening Time: {temple['opening']}</p>
            <p>Closing Time: {temple['closing']}</p>
            <p>Today's Theme: {theme}</p>
            <p>{'Ashtami Special Theme' if is_ashtami else TODAY + ' Special Theme'}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Correct individual deity photograph

    image_path = BASE_DIR / temple["image"]

    if image_path.is_file():

        st.image(
            str(image_path),
            use_container_width=True,
            caption=temple["name"]
        )

    else:

        st.warning(
            f"Photograph not found: {temple['image']}. "
            "Upload this image into the application folder."
        )

    st.markdown(
        '<div class="section-heading">🪔 Daily Puja & Aarti Schedule</div>',
        unsafe_allow_html=True
    )

    for activity, timing in temple["schedule"]:

        st.markdown(
            f"""
            <div class="schedule-item">
                🪔 <b>{timing}</b> — {activity}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        f"""
        <div style="
            background:{theme};
            padding:15px;
            border-radius:12px;
            margin-top:20px;
            text-align:center;
            color:#222;
        ">
        <b>🙏 {temple['subtitle']} 🙏</b>
        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------------------
# MAIN APPLICATION HEADER
# ------------------------------------------------------------

st.markdown(
    '<div class="main-title">🙏 HAZRA BARI VIRTUAL MANDIR 🙏</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Virtual Darshan • Seva • Bhakti</div>',
    unsafe_allow_html=True
)

st.divider()

# ------------------------------------------------------------
# DATE AND TIME
# ------------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Today", TODAY)

with col2:
    st.metric("Date (IST)", TODAY_DATE)

with col3:
    st.metric("Current Time (IST)", CURRENT_TIME)

st.divider()

# ------------------------------------------------------------
# ASHTAMI CONTROL
# ------------------------------------------------------------

st.sidebar.title("🙏 Temple Control")

st.sidebar.info(
    "Ashtami mode changes all four temple themes "
    "to their individual special colours."
)

is_ashtami = st.sidebar.toggle(
    "Enable Ashtami Special Theme",
    value=False,
    key="ashtami_mode"
)

if is_ashtami:
    st.success("🌺 Ashtami Special Temple Themes Activated")
else:
    st.info("Today's automatic weekday themes are active.")

st.divider()

# ------------------------------------------------------------
# FOUR TEMPLE TABS
# ------------------------------------------------------------

st.subheader("🏛️ Explore Our Four Temples")

tabs = st.tabs([
    "🔴 Durga Mandir",
    "🔵 Shiva Mandir",
    "🟢 Ganesh Mandir",
    "🟡 Kartikeya Mandir"
])

temple_ids = [
    "durga",
    "shiva",
    "ganesh",
    "kartikeya"
]

for tab, temple_id in zip(tabs, temple_ids):

    with tab:

        display_temple(
            temple_id,
            is_ashtami
        )

# ------------------------------------------------------------
# WEEKDAY COLOUR INFORMATION
# ------------------------------------------------------------

st.divider()

st.header("🎨 Weekly Temple Theme Calendar")

for temple_id, temple in TEMPLES.items():

    with st.expander(temple["name"] + " - Weekly Colours"):

        for day, color in temple["weekday_colors"].items():

            st.markdown(
                f"""
                <div style="
                    display:flex;
                    align-items:center;
                    margin:8px;
                    gap:12px;
                ">
                    <div style="
                        background:{color};
                        width:45px;
                        height:28px;
                        border-radius:7px;
                    "></div>
                    <b>{day}</b>
                    <span>{color}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            f"""
            **Ashtami special colour:** {temple['ashtami_color']}
            """,
        )

# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------

st.divider()

st.markdown("""
<div class="footer">
    🙏 HAZRA BARI 🙏<br>
    May Maa Durga, Mahadev, Ganesh Ji and Kartikeya
    bless everyone.<br><br>
    Virtual Darshan • Seva • Bhakti
</div>
""", unsafe_allow_html=True)
