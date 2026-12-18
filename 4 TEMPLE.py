
# ============================================================
# HAZRA BARI VIRTUAL MANDIR
# FOUR INDEPENDENT TEMPLES - THEME AND TIMETABLE ENGINE
# ============================================================

import streamlit as st
from datetime import datetime
from pathlib import Path

# ------------------------------------------------------------
# TEMPLE CONFIGURATION
# ------------------------------------------------------------

TEMPLE_CONFIG = {
    "durga": {
        "name": "Maa Durga Mandir",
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
# THEME ENGINE
# ------------------------------------------------------------

def get_temple_theme(temple_id, is_ashtami=False):

    temple = TEMPLE_CONFIG[temple_id]

    if is_ashtami:
        return temple["ashtami_color"]

    weekday = datetime.now().strftime("%A")

    return temple["weekday_colors"][weekday]


# ------------------------------------------------------------
# DISPLAY INDIVIDUAL TEMPLE
# ------------------------------------------------------------

def show_temple(temple_id, is_ashtami=False):

    temple = TEMPLE_CONFIG[temple_id]

    theme = get_temple_theme(
        temple_id,
        is_ashtami
    )

    st.markdown(
        f"""
        <div style="
            background:{theme};
            padding:18px;
            border-radius:15px;
            text-align:center;
            color:#222;
            margin-bottom:15px;
        ">
            <h2>{temple['name']}</h2>
            <p>Opening: {temple['opening']}</p>
            <p>Closing: {temple['closing']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    image_path = Path(__file__).parent / temple["image"]

    if image_path.exists():
        st.image(
            str(image_path),
            use_container_width=True
        )
    else:
        st.warning(
            f"Please add {temple['image']} "
            "to the application folder."
        )

    st.subheader("Daily Temple Schedule")

    for activity, timing in temple["schedule"]:
        st.write(f"🪔 {timing} — {activity}")


# ------------------------------------------------------------
# FOUR TEMPLE DASHBOARD
# ------------------------------------------------------------

def show_four_temples(is_ashtami=False):

    st.title("🙏 HAZRA BARI VIRTUAL MANDIR")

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
            show_temple(
                temple_id,
                is_ashtami
            )


# ------------------------------------------------------------
# CALL FROM YOUR MAIN APPLICATION
# ------------------------------------------------------------

# IMPORTANT:
# Connect is_ashtami to your existing Panchang/Tithi engine.
# Do not use a fixed date to detect Ashtami.

# Example:
# show_four_temples(is_ashtami=current_tithi == "Ashtami")
