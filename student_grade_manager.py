
import streamlit as st
import pandas as pd


# ==========================================
# SECTION 1: APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Grade or Get Roasted",
    page_icon="🎮",
    layout="wide"
)


# ==========================================
# SECTION 2: SESSION STATE
# ==========================================

if "students" not in st.session_state:
    st.session_state.students = []

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ==========================================
# SECTION 3: CUSTOM GAMING THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #0b0b16, #17112b, #101820
    );
    color: #ffffff;
}

h1 {
    color: #b6ff40 !important;
    text-shadow: 0 0 15px #77ff3344;
}

h2, h3 {
    color: #c4a5ff !important;
}

[data-testid="stMetric"] {
    background-color: #211b35;
    border: 1px solid #7755cc;
    padding: 18px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #b6ff40 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg, #7028e4, #a855f7
    );
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    min-height: 45px;
}

.stButton > button:hover {
    border: 1px solid #b6ff40;
    box-shadow: 0 0 12px #b6ff4066;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #171126;
}

.gaming-banner {
    background: linear-gradient(
        90deg, #241044, #172e28
    );
    border: 1px solid #8755dd;
    border-radius: 15px;
    padding: 25px;
    text-align: center;
    margin-bottom: 20px;
}

.gaming-banner h2 {
    color: #b6ff40 !important;
    margin: 0;
}

.gaming-banner p {
    color: #dddddd;
    margin-top: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SECTION 4: GRADING FUNCTION
# ==========================================

def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "F"


# ==========================================
# SECTION 5: ROAST ENGINE
# ==========================================

def get_roast(grade, gaming_hours):

    if grade == "A+":
        return (
            "🏆 LEGENDARY! Academic final boss unlocked. "
            "Even your textbooks need your autograph!"
        )

    elif grade == "A":
        return (
            "😎 Main character energy! "
            "Your academic XP is looking impressive."
        )

    elif grade == "B":
        return (
            "🎮 Solid performance, player! "
            "Complete a few more study missions "
            "to unlock Grade A."
        )

    elif grade == "C":
        return (
            "🐢 Your grades are buffering. "
            "Time to upgrade your study skills "
            "instead of your gaming setup!"
        )

    elif grade == "D":

        if gaming_hours > 1:
            return (
                "🔥 Bro, your GTA 6 character is "
                "progressing faster than your academics!"
            )

        return (
            "🔥 Your academic XP needs a boost. "
            "Time to complete those revision missions!"
        )

    else:

        if gaming_hours > 1:
            return (
                "💀 WASTED! Your next mission is not "
                "in GTA 6. It is at the study desk!"
            )

        return (
            "💀 Mission unsuccessful! "
            "Respawn at the study desk. "
            "Your comeback story starts now!"
        )


# ==========================================
# SECTION 6: IMPROVEMENT RECOMMENDATIONS
# ==========================================

def get_recommendation(average, gaming_hours):

    if average < 70 and gaming_hours > 1:

        return (
            "🎮 Side Quest: Reduce GTA 6 gaming time "
            "and dedicate more time to revision. "
            "Earn academic XP before gaming XP!"
        )

    elif average < 70:

        return (
            "📚 Side Quest: Focus on your weakest "
            "subjects, practise regularly and ask "
            "your teachers for help."
        )

    elif average >= 90:

        return (
            "🏆 Legendary achievement! Maintain your "
            "study routine and help other students."
        )

    else:

        return (
            "🚀 Keep improving and maintain a healthy "
            "balance between gaming and academics."
        )


# ==========================================
# SECTION 7: APPLICATION HEADER
# ==========================================

st.markdown("""
<div class="gaming-banner">
    <h2>🎮 ACADEMIC SURVIVAL MODE</h2>
    <p>Complete your study missions. Earn academic XP.</p>
</div>
""", unsafe_allow_html=True)

st.title("🎮 Grade or Get Roasted")

st.subheader("Less GTA. More GPA.")

st.caption(
    "Your grades have entered the chat. "
    "Your excuses have left the server."
)

st.divider()


# ==========================================
# SECTION 8: SIDEBAR
# ==========================================

with st.sidebar:

    st.header("🎮 Mission Control")

    st.write("Welcome to Academic Survival Mode!")

    st.divider()

    st.subheader("🏅 Grade Ranking")

    st.markdown("""
    - **A+** : 90 - 100
    - **A** : 80 - Below 90
    - **B** : 70 - Below 80
    - **C** : 60 - Below 70
    - **D** : 50 - Below 60
    - **F** : Below 50
    """)

    st.divider()

    st.metric(
        "Registered Players",
        len(st.session_state.students)
    )

    st.info(
        "Study first. Game later. "
        "Become the final boss of your classroom!"
    )

    st.caption("Version 1.0")


# ==========================================
# SECTION 9: STUDENT PROFILE
# ==========================================

st.header("👤 Player Profile")

student_name = st.text_input(
    "Enter student name",
    placeholder="Enter your name, legend!"
)

gaming_hours = st.slider(
    "Daily GTA 6 gaming hours",
    min_value=0.0,
    max_value=12.0,
    value=2.0,
    step=0.5
)


# ==========================================
# SECTION 10: SUBJECT MARKS
# ==========================================

st.header("📚 Enter Your Exam Scores")

col1, col2 = st.columns(2)

with col1:

    english = st.number_input(
        "English",
        min_value=0,
        max_value=100
    )

    maths = st.number_input(
        "Mathematics",
        min_value=0,
        max_value=100
    )

    science = st.number_input(
        "Science",
        min_value=0,
        max_value=100
    )

with col2:

    social = st.number_input(
        "Social Science",
        min_value=0,
        max_value=100
    )

    computer = st.number_input(
        "Computer Science",
        min_value=0,
        max_value=100
    )


# ==========================================
# SECTION 11: CALCULATE RESULTS
# ==========================================

total = english + maths + science + social + computer

average = total / 5

grade = calculate_grade(average)

status = "PASSED" if average >= 50 else "FAILED"

roast = get_roast(grade, gaming_hours)

recommendation = get_recommendation(
    average,
    gaming_hours
)


# ==========================================
# SECTION 12: CREATE STUDENT RECORD
# ==========================================

student_record = {
    "Name": student_name.strip(),
    "English": english,
    "Mathematics": maths,
    "Science": science,
    "Social Science": social,
    "Computer Science": computer,
    "Total": total,
    "Average": round(average, 2),
    "Grade": grade,
    "Status": status,
    "Gaming Hours": gaming_hours
}


# ==========================================
# SECTION 13: APPLICATION BUTTONS
# ==========================================

st.divider()

button1, button2 = st.columns(2)

with button1:

    reveal = st.button(
        "🔥 Reveal My Grades & Roast",
        type="primary"
    )

with button2:

    save = st.button(
        "💾 Save Student Record"
    )


# ==========================================
# SECTION 14: REVEAL STUDENT RESULTS
# ==========================================

if reveal:

    if not student_name.strip():

        st.warning("Enter your name first, player!")

    else:

        st.session_state.last_result = {
            **student_record,
            "Roast": roast,
            "Recommendation": recommendation
        }

        if average >= 80:
            st.balloons()


# ==========================================
# SECTION 15: SAVE STUDENT RECORD
# ==========================================

if save:

    if not student_name.strip():

        st.warning("Enter your name first, player!")

    else:

        existing_names = [
            student["Name"].casefold()
            for student in st.session_state.students
        ]

        if student_name.strip().casefold() in existing_names:

            st.warning(
                "This player already exists in the "
                "leaderboard. Delete the old record "
                "before saving a new one."
            )

        else:

            st.session_state.students.append(
                student_record
            )

            st.session_state.last_result = {
                **student_record,
                "Roast": roast,
                "Recommendation": recommendation
            }

            st.success(
                "💾 Student record saved successfully!"
            )


# ==========================================
# SECTION 16: DISPLAY REPORT CARD
# ==========================================

if st.session_state.last_result is not None:

    result = st.session_state.last_result

    st.divider()

    st.header("🏆 Academic Scoreboard")

    st.write(f"Player: {result['Name']}")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Marks",
        f"{result['Total']}/500"
    )

    c2.metric(
        "Average",
        f"{result['Average']:.1f}%"
    )

    c3.metric(
        "Grade",
        result["Grade"]
    )

    c4.metric(
        "Mission Status",
        result["Status"]
    )

    st.progress(result["Average"] / 100)

    st.subheader("🔥 Roast Engine")

    if result["Average"] >= 80:

        st.success(result["Roast"])

    elif result["Average"] >= 50:

        st.warning(result["Roast"])

    else:

        st.error(result["Roast"])

    st.info(result["Recommendation"])

    st.subheader("📊 Subject Performance")

    subject_scores = {
        "English": result["English"],
        "Mathematics": result["Mathematics"],
        "Science": result["Science"],
        "Social Science": result["Social Science"],
        "Computer Science": result["Computer Science"]
    }

    subject_df = pd.DataFrame(
        list(subject_scores.items()),
        columns=["Subject", "Marks"]
    )

    st.bar_chart(
        subject_df.set_index("Subject")
    )


# ==========================================
# SECTION 17: STUDENT LEADERBOARD
# ==========================================

st.divider()

st.header("🏆 Academic Leaderboard")

if st.session_state.students:

    df = pd.DataFrame(
        st.session_state.students
    )

    df = df.sort_values(
        by="Average",
        ascending=False
    ).reset_index(drop=True)

    df.insert(
        0,
        "Rank",
        df["Average"].rank(
            method="min",
            ascending=False
        ).astype(int)
    )

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )


    # ======================================
    # SECTION 18: CLASS STATISTICS
    # ======================================

    st.subheader("📈 Class Performance Statistics")

    total_students = len(df)

    class_average = df["Average"].mean()

    passed_students = int(
        (df["Status"] == "PASSED").sum()
    )

    failed_students = int(
        (df["Status"] == "FAILED").sum()
    )

    pass_percentage = (
        passed_students / total_students
    ) * 100

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Students",
        total_students
    )

    c2.metric(
        "Class Average",
        f"{class_average:.1f}%"
    )

    c3.metric(
        "Passed",
        passed_students
    )

    c4.metric(
        "Failed",
        failed_students
    )

    st.metric(
        "Class Pass Percentage",
        f"{pass_percentage:.1f}%"
    )

    st.progress(pass_percentage / 100)


    # ======================================
    # SECTION 19: TOP PERFORMER
    # ======================================

    top_student = df.iloc[0]

    st.success(
        f"🥇 Top Performer: {top_student['Name']} "
        f"with {top_student['Average']:.1f}%"
    )

    st.subheader("📊 Player Performance Comparison")

    st.bar_chart(
        df.set_index("Name")["Average"]
    )


    # ======================================
    # SECTION 20: CSV DOWNLOAD
    # ======================================

    export_df = df.copy()

    # Prevent spreadsheet formula injection
    export_df["Name"] = export_df["Name"].apply(
        lambda name: "'" + name
        if name.startswith(("=", "+", "-", "@"))
        else name
    )

    csv = export_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Student Grade Report",
        data=csv,
        file_name="student_grade_report.csv",
        mime="text/csv"
    )


    # ======================================
    # SECTION 21: DELETE STUDENT
    # ======================================

    st.divider()

    st.subheader("⚙️ Manage Player Records")

    selected_student = st.selectbox(
        "Select student to delete",
        df["Name"].tolist()
    )

    if st.button("🗑️ Delete Selected Student"):

        st.session_state.students = [
            student
            for student in st.session_state.students
            if student["Name"] != selected_student
        ]

        last_result = st.session_state.last_result

        if last_result is not None:
            if last_result["Name"] == selected_student:
                st.session_state.last_result = None

        st.rerun()


    # ======================================
    # SECTION 22: RESET LEADERBOARD
    # ======================================

    confirm_reset = st.checkbox(
        "Confirm deletion of all student records"
    )

    if st.button(
        "🚨 Reset Entire Leaderboard",
        disabled=not confirm_reset
    ):

        st.session_state.students = []

        st.session_state.last_result = None

        st.rerun()

else:

    st.info(
        "No players registered yet. "
        "Save your first student to unlock "
        "the academic leaderboard!"
    )


# ==========================================
# SECTION 23: FOOTER
# ==========================================

st.divider()

st.caption(
    "🎮 Grade or Get Roasted | Version 1.0 | "
    "Developed by RajaGopal | "
    "Generative AI Learning Journey - Day 4"
)

st.caption(
    "Built with Python, Streamlit and Pandas. "
    "Learn. Build. Operate."
)
