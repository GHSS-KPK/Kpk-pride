import streamlit as st
import pandas as pd
import random
import io
from datetime import date

st.set_page_config(page_title="KPK Pride", page_icon="🏫", layout="wide")
today = date.today()

# ===== SIDEBAR ARROW HIDE =====
st.markdown("""
<style>
[data-testid="collapsedControl"] {display:none}
[data-testid="stSidebar"] {display:none}
#MainMenu {visibility:hidden}
footer {visibility:hidden}

/* KEELA BOTTOM BAR - BLUE ILLA, WHITE DA */
.bottom-bar{
    position:fixed; bottom:0; left:0; right:0; z-index:999;
    background:white;
    display:flex; justify-content:space-around;
    padding:8px 0 12px 0; border-top:3px solid #ff5722;
    box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
}
.bottom-bar a{
    text-decoration:none; text-align:center; color:#0f2043;
    flex:1; display:flex; flex-direction:column; align-items:center;
    font-size:12px; font-weight:bold; padding:5px;
}
.bottom-bar a .icon{ font-size:26px; display:block; }
.bottom-bar a.active{ color:#ff5722; background:#fff0e6; border-radius:12px; }
.block-container{ padding-bottom:90px !important; }
.kalvi-box{
    background: linear-gradient(135deg,#ff9800,#ff5722);
    padding:15px; border-radius:15px; text-align:center; color:white;
}
</style>
""", unsafe_allow_html=True)

page = st.query_params.get("page", "Home")

def nav_link(name, icon, label):
    active = "active" if page == name else ""
    return f'<a href="?page={name}" class="{active}"><span class="icon">{icon}</span>{label}</a>'

# ===== TITLE - CHINNA SIZE AH MAATHITEN DA =====
st.markdown("""
<h2 style='font-size:20px; margin:0; padding:0; color:#0f2043;'>
🏫 GHSS KPK - Kalvi Siragu
</h2>
<p style='font-size:12px; color:grey; margin:0;'>School App</p>
""", unsafe_allow_html=True)

# ===== KALVI SIRAGU + MOTIVATION =====
quotes = [
    "Life is like Coding, if there is an Error, Debug it and Try Again!",
    "Education is like WiFi, Without it you cannot Connect to Success!",
    "Hard Work is the Password to Success, No Shortcut!",
    "Don't Copy-Paste your Dreams, Type your own Success Story!",
    "Be like Google, Search for Knowledge Every Day!",
    "Your Brain has 86 Billion Cells, Use them to Learn Every Day!",
    "Like DNA, Your Hard Work will Create Your Future!",
    "Your Heart Beats for Dreams, Keep it Beating with Education!",
    "Like a Cell Grows, Your Knowledge Should Grow Every Day!",
    "Life is like Photosynthesis, Take Light from Books and Grow!"
]
random.seed(today.toordinal())
today_quote = random.choice(quotes)

st.markdown(f"""
<div class="kalvi-box">
<h3 style='font-size:18px; margin:0;'>✨ Kalvi Siragu</h3>
<p>"{today_quote}"</p>
<small>📌 Daily Motivation</small>
</div>
""", unsafe_allow_html=True)

# =================================================
# 1. HOME
# =================================================
if page == "Home":
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Students", "52")
    c2.metric("Teaching Staff", "18")
    c3.metric("Last Year Result", "92%")
    st.success("Keela iruka bars ah click pannu da - Groups / Public Exam / Result Entry")

# =================================================
# 2. GROUPS
# =================================================
elif page == "Groups":
    st.subheader("Groups")
    selected = st.selectbox("Select Group", ["Computer Maths", "Bio Maths", "Bio Computer"])
    subjects_tuple = {
        "Computer Maths": ["Tamil", "English", "Maths", "Physics", "Chemistry", "Computer Science"],
        "Bio Maths": ["Tamil", "English", "Maths", "Physics", "Chemistry", "Biology"],
        "Bio Computer": ["Tamil", "English", "Physics", "Chemistry", "Biology", "Computer Science"]
    }
    marks_list = {
        "Computer Maths": [95, 88, 92, 85, 90, 98],
        "Bio Maths": [90, 85, 88, 92, 89, 94],
        "Bio Computer": [92, 86, 90, 88, 95, 97]
    }
    total_students = {"Computer Maths": 24, "Bio Maths": 16, "Bio Computer": 12}
    exam_timetable = {
        "Computer Maths": [{"Date": "2026-01-05", "Subject": "Tamil"},{"Date": "2026-01-07", "Subject": "English"},{"Date": "2026-01-09", "Subject": "Maths"},{"Date": "2026-01-11", "Subject": "Physics"},{"Date": "2026-01-13", "Subject": "Chemistry"},{"Date": "2026-01-15", "Subject": "Computer Science"}],
        "Bio Maths": [{"Date": "2026-01-05", "Subject": "Tamil"},{"Date": "2026-01-07", "Subject": "English"},{"Date": "2026-01-09", "Subject": "Maths"},{"Date": "2026-01-11", "Subject": "Physics"},{"Date": "2026-01-13", "Subject": "Chemistry"},{"Date": "2026-01-15", "Subject": "Biology"}],
        "Bio Computer": [{"Date": "2026-01-05", "Subject": "Tamil"},{"Date": "2026-01-07", "Subject": "English"},{"Date": "2026-01-09", "Subject": "Physics"},{"Date": "2026-01-11", "Subject": "Chemistry"},{"Date": "2026-01-13", "Subject": "Biology"},{"Date": "2026-01-15", "Subject": "Computer Science"}]
    }
    practical_timetable = {
        "Computer Maths": [{"Date": "2026-01-20", "Subject": "Physics Practical"},{"Date": "2026-01-21", "Subject": "Chemistry Practical"},{"Date": "2026-01-22", "Subject": "Computer Science Practical"}],
        "Bio Maths": [{"Date": "2026-01-20", "Subject": "Physics Practical"},{"Date": "2026-01-21", "Subject": "Chemistry Practical"},{"Date": "2026-01-22", "Subject": "Biology Practical"}],
        "Bio Computer": [{"Date": "2026-01-20", "Subject": "Physics Practical"},{"Date": "2026-01-21", "Subject": "Chemistry Practical"},{"Date": "2026-01-22", "Subject": "Biology Practical"},{"Date": "2026-01-23", "Subject": "Computer Science Practical"}]
    }
    st.info(f"Total Students in {selected}: {total_students[selected]}")
    st.write(subjects_tuple[selected])
    st.subheader("School Exam Timetable")
    st.table(pd.DataFrame(exam_timetable[selected]))
    st.subheader("Practical Timetable")
    st.table(pd.DataFrame(practical_timetable[selected]))
    st.subheader("Marks")
    df_marks = pd.DataFrame({"Subject": subjects_tuple[selected], "Marks": marks_list[selected]})
    st.bar_chart(df_marks.set_index("Subject"))
    st.table(df_marks)

# =================================================
# 3. PUBLIC EXAM
# =================================================
elif page == "Public":
    st.subheader("Public Exam Time Table 2027")
    exam_class = st.selectbox("Select Class", ["12th - Plus Two", "10th - SSLC"])
    if exam_class == "12th - Plus Two":
        public_exam = [
            {"Date": "2027-03-03", "Subject": "Tamil"},
            {"Date": "2027-03-08", "Subject": "English"},
            {"Date": "2027-03-12", "Subject": "Chemistry / Accountancy / Geography"},
            {"Date": "2027-03-15", "Subject": "Computer Science / Computer Applications"},
            {"Date": "2027-03-19", "Subject": "Biology / Botany / History"},
            {"Date": "2027-03-23", "Subject": "Physics / Economics"},
            {"Date": "2027-03-29", "Subject": "Maths / Zoology / Commerce"},
        ]
    else:
        public_exam = [
            {"Date": "2027-03-17", "Subject": "Tamil"},
            {"Date": "2027-03-25", "Subject": "English"},
            {"Date": "2027-03-31", "Subject": "Mathematics"},
            {"Date": "2027-04-05", "Subject": "Science"},
            {"Date": "2027-04-09", "Subject": "Social Science"},
            {"Date": "2027-04-12", "Subject": "Optional Language"},
        ]
    for row in public_exam:
        exam_d = date.fromisoformat(row["Date"])
        diff = (exam_d - today).days
        row["Days Left"] = f"{diff} Days Left" if diff > 0 else "Exam Today" if diff == 0 else "Completed"
    st.table(pd.DataFrame(public_exam))
    first_exam = date.fromisoformat(public_exam[0]["Date"])
    left = (first_exam - today).days
    st.success(f"{exam_class} Exam starts in {left} Days")
    st.progress(min(100, max(0, 100 - left)) / 100)

# =================================================
# 4. RESULT ENTRY
# =================================================
elif page == "Result":
    st.title("School Result Entry")
    FILE = "school_result.csv"
    columns = ["Sl. No.","Name of the School","UDISE Code","School Type Govt. / Aided",
    "NO OF APPEARED","NO OF PASSED","NO OF FAILED","PASS PERCENTAGE",
    "NO.OF FAILED IN SINGLE SUBJECT","NO OF. FAILED IN TWO SUBJECTS",
    "NO. OF FAILED IN THREE SUBJECTS","NO. OF FAILED IN FOUR SUBJECTS",
    "NO OF FAILED IN FIVE SUBJECTS","NO OF FAILED IN SIX SUBJECTS"]
    try:
        df = pd.read_csv(FILE, dtype={"UDISE Code": str})
        if list(df.columns) != columns:
            df = pd.DataFrame(columns=columns)
    except Exception:
        df = pd.DataFrame(columns=columns)
    with st.form("entry_form"):
        school = st.text_input("Name of the School")
        udise = st.text_input("UDISE Code", max_chars=11)
        school_type = st.selectbox("School Type Govt. / Aided", ["Govt.", "Aided"])
        appeared = st.number_input("NO OF APPEARED", min_value=0, step=1)
        passed = st.number_input("NO OF PASSED", min_value=0, step=1)
        f1 = st.number_input("NO.OF FAILED IN SINGLE SUBJECT", min_value=0, step=1)
        f2 = st.number_input("NO OF. FAILED IN TWO SUBJECTS", min_value=0, step=1)
        f3 = st.number_input("NO. OF FAILED IN THREE SUBJECTS", min_value=0, step=1)
        f4 = st.number_input("NO. OF FAILED IN FOUR SUBJECTS", min_value=0, step=1)
        f5 = st.number_input("NO OF FAILED IN FIVE SUBJECTS", min_value=0, step=1)
        f6 = st.number_input("NO OF FAILED IN SIX SUBJECTS", min_value=0, step=1)
        submit = st.form_submit_button("Save")
    if submit:
        failed = appeared - passed
        percentage = round(passed / appeared * 100, 2) if appeared else 0
        total_failed = f1 + f2 + f3 + f4 + f5 + f6
        if len(udise) != 11 or not udise.isdigit():
            st.error("UDISE Code must be 11 digits")
        elif passed > appeared:
            st.error("Passed cannot be more than Appeared")
        elif total_failed != failed:
            st.error(f"Single to Six subject total ({total_failed}) must equal Failed ({failed})")
        else:
            df.loc[len(df)] = [len(df)+1, school, udise, school_type,
                appeared, passed, failed, percentage, f1, f2, f3, f4, f5, f6]
            df.to_csv(FILE, index=False)
            st.success("Saved successfully")
            st.rerun()
    st.dataframe(df, use_container_width=True)
    if not df.empty:
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Result")
        st.download_button("Download Excel", output.getvalue(), "result.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

# ===== KEELA BOTTOM BAR =====
st.markdown(f"""
<div class="bottom-bar">
{nav_link("Home", "🏠", "Home")}
{nav_link("Groups", "👨‍🎓", "Groups")}
{nav_link("Public", "📝", "Public Exam")}
{nav_link("Result", "✍️", "Result Entry")}
</div>
""", unsafe_allow_html=True)
