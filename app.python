import streamlit as st
import pandas as pd
import random
import os
from datetime import date

st.set_page_config(page_title="GHSS KPK - Kalvi Siragu", layout="wide")
st.title("🏫 GHSS KPK - Kalvi Siragu")
st.markdown("### Welcome to Our School App")
today = date.today()

# =================================================
# 1. PUBLIC EXAM TIMETABLE + COUNTDOWN
# =================================================
st.subheader("📅 10th & 12th Public Exam Time Table 2027")

exam_class = st.selectbox("Class Select Pannu pa", ["12th - Plus Two", "10th - SSLC"])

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
    left = (exam_d - today).days
    if left > 0:
        row["Days Left"] = f"{left} Days Left ⏰"
    elif left == 0:
        row["Days Left"] = "INNIKU EXAM! 🔥"
    else:
        row["Days Left"] = "Mudinjiduchu ✅"

st.table(pd.DataFrame(public_exam))

first_exam = date.fromisoformat(public_exam[0]["Date"])
main_left = (first_exam - today).days
st.success(f"{exam_class} Exam Start aaga innum **{main_left} Days** than iruku pa! Padikalam vaa! 💪")
st.progress(min(100, max(0, 100 - main_left)) / 100)

# =================================================
# 2. DAILY MOTIVATION - COMPUTER + BIOLOGY - ENGLISH
# =================================================
st.divider()
st.subheader("💬 Daily Motivation")
quotes = [
    # Computer - 5
    "Life is like Coding, if there is an Error, Debug it and Try Again! 💻",
    "Education is like WiFi, Without it you cannot Connect to Success! 📶",
    "Hard Work is the Password to Success, No Shortcut! 🔑",
    "Don't Copy-Paste your Dreams, Type your own Success Story! ⌨️",
    "Be like Google, Search for Knowledge Every Day! 🔍",
    # Biology - 5
    "Your Brain has 86 Billion Cells, Use them to Learn Every Day! 🧠",
    "Like DNA, Your Hard Work will Create Your Future! 🧬",
    "Your Heart Beats for Dreams, Keep it Beating with Education! ❤️",
    "Like a Cell Grows, Your Knowledge Should Grow Every Day! 🌱",
    "Life is like Photosynthesis, Take Light from Books and Grow! 🌿"
]
random.seed(today.toordinal())
st.info(random.choice(quotes))

# =================================================
# 3. GROUPS - COURSES
# =================================================
st.divider()
courses_list = ["Computer Maths", "Bio Maths", "Bio Computer"]
selected = st.selectbox("Group Select Pannunga", courses_list)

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
total_students = {
    "Computer Maths": 24,
    "Bio Maths": 16,
    "Bio Computer": 12
}
exam_timetable = {
    "Computer Maths": [
        {"Date": "2026-01-05", "Subject": "Tamil"},
        {"Date": "2026-01-07", "Subject": "English"},
        {"Date": "2026-01-09", "Subject": "Maths"},
        {"Date": "2026-01-11", "Subject": "Physics"},
        {"Date": "2026-01-13", "Subject": "Chemistry"},
        {"Date": "2026-01-15", "Subject": "Computer Science"}
    ],
    "Bio Maths": [
        {"Date": "2026-01-05", "Subject": "Tamil"},
        {"Date": "2026-01-07", "Subject": "English"},
        {"Date": "2026-01-09", "Subject": "Maths"},
        {"Date": "2026-01-11", "Subject": "Physics"},
        {"Date": "2026-01-13", "Subject": "Chemistry"},
        {"Date": "2026-01-15", "Subject": "Biology"}
    ],
    "Bio Computer": [
        {"Date": "2026-01-05", "Subject": "Tamil"},
        {"Date": "2026-01-07", "Subject": "English"},
        {"Date": "2026-01-09", "Subject": "Physics"},
        {"Date": "2026-01-11", "Subject": "Chemistry"},
        {"Date": "2026-01-13", "Subject": "Biology"},
        {"Date": "2026-01-15", "Subject": "Computer Science"}
    ]
}
practical_timetable = {
    "Computer Maths": [
        {"Date": "2026-01-20", "Subject": "Physics Practical"},
        {"Date": "2026-01-21", "Subject": "Chemistry Practical"},
        {"Date": "2026-01-22", "Subject": "Computer Science Practical"}
    ],
    "Bio Maths": [
        {"Date": "2026-01-20", "Subject": "Physics Practical"},
        {"Date": "2026-01-21", "Subject": "Chemistry Practical"},
        {"Date": "2026-01-22", "Subject": "Biology Practical"}
    ],
    "Bio Computer": [
        {"Date": "2026-01-20", "Subject": "Physics Practical"},
        {"Date": "2026-01-21", "Subject": "Chemistry Practical"},
        {"Date": "2026-01-22", "Subject": "Biology Practical"},
        {"Date": "2026-01-23", "Subject": "Computer Science Practical"}
    ]
}

st.info(f"{selected} la Total Students: {total_students[selected]}")
st.subheader(f"📚 {selected} - Subjects")
st.write(subjects_tuple[selected])
st.subheader("📝 School Exam Timetable")
st.table(pd.DataFrame(exam_timetable[selected]))
st.subheader("🔬 Practical Timetable")
st.table(pd.DataFrame(practical_timetable[selected]))
st.subheader("📊 Marks")
df = pd.DataFrame({"Subject": subjects_tuple[selected], "Marks": marks_list[selected]})
st.bar_chart(df.set_index("Subject"))
st.table(df)

# =================================================
# 4. MINI QUIZ GAME - THALAIVARGAL - GK HISTORY
# =================================================
st.divider()
st.subheader("🎮 Quiz Game - Thalaivargal Pathi Theriyuma?")
st.write("Correct answer ah select pannu pa!")

q1 = st.radio("1. India oda Father of Nation yaaru?", ["Mahatma Gandhi", "Nehru", "Ambedkar"], key="q1")
q2 = st.radio("2. Tamil Nadu oda Kalvi Thanthai yaaru?", ["Kamarajar", "Periyar", "Anna"], key="q2")
q3 = st.radio("3. Indian Constitution ah ezhuthuna thalaivar yaaru?", ["Dr. B.R. Ambedkar", "Gandhi", "Bhagat Singh"], key="q3")
q4 = st.radio("4. Mahakavi nu yaara kupduvanga?", ["Bharathiyar", "Bharathidasan", "Kavimani"], key="q4")
q5 = st.radio("5. Pagutharivu Thanthai nu yaara soluvanga?", ["Periyar E.V. Ramasamy", "Kamarajar", "Rajaji"], key="q5")
q6 = st.radio("6. India oda First Prime Minister yaaru?", ["Jawaharlal Nehru", "Sardar Patel", "Gandhi"], key="q6")
q7 = st.radio("7. Velu Nachiyar enna seithanga?", ["British ah ethirthu por seithanga", "Padam ezhuthinanga", "Padal ezhuthinanga"], key="q7")
q8 = st.radio("8. Netaji nu yaara kupduvanga?", ["Subhas Chandra Bose", "Bhagat Singh", "Nehru"], key="q8")

if st.button("✅ Check My Score"):
    score = 0
    if q1 == "Mahatma Gandhi": score += 1
    if q2 == "Kamarajar": score += 1
    if q3 == "Dr. B.R. Ambedkar": score += 1
    if q4 == "Bharathiyar": score += 1
    if q5 == "Periyar E.V. Ramasamy": score += 1
    if q6 == "Jawaharlal Nehru": score += 1
    if q7 == "British ah ethirthu por seithanga": score += 1
    if q8 == "Subhas Chandra Bose": score += 1
    st.success(f"Un Score: {score} / 8")
    if score == 8:
        st.balloons()
        st.write("Semma pa! Full Mark! Nee History King/Queen! 🏆")
    elif score >= 5:
        st.write("Super pa! Thalaivargal pathi nalla theriyuthu! 💪")
    else:
        st.write("Paravalla pa! Thumba padichu try pannu! 📚")

# =================================================
# 5. SUBJECT RESULT ENTRY - NEE ANUPUNA CODE
# =================================================
st.divider()
st.subheader("📊 Subject Result Entry")

FILE = "data.csv"
columns = ["Sl. No.","Name of the School","UDISE No.","School Type Govt. / Aided",
"NAME OF THE TEACHER","Subject","Appeared","Passed","Failed",
"No. of Students failed in this subject only","No. of students scored exactly 35 marks"]

if os.path.exists(FILE):
    df2 = pd.read_csv(FILE, dtype={"UDISE No.": str})
else:
    df2 = pd.DataFrame(columns=columns)

with st.form("entry_form"):
    school = st.text_input("Name of the School")
    udise = st.text_input("UDISE No.", max_chars=11)
    school_type = st.selectbox("School Type", ["Govt.", "Aided"])
    teacher = st.text_input("Name of the Teacher")
    subject = st.selectbox("Subject", ["Tamil","English","Maths","Science","Social Science"])
    appeared = st.number_input("Appeared", min_value=0, step=1)
    passed = st.number_input("Passed", min_value=0, step=1)
    failed_only = st.number_input("No. of Students failed in this subject only", min_value=0, step=1)
    scored_35 = st.number_input("No. of students scored exactly 35 marks", min_value=0, step=1)
    submit = st.form_submit_button("Save")

if submit:
    failed = appeared - passed
    if len(udise) != 11 or not udise.isdigit():
        st.error("UDISE No. must be 11 digits")
    elif passed > appeared:
        st.error("Passed cannot be more than Appeared")
    elif failed_only > failed:
        st.error("Failed in this subject only cannot be more than Failed")
    elif scored_35 > passed:
        st.error("Scored exactly 35 cannot be more than Passed")
    else:
        new = [len(df2)+1, school, udise, school_type, teacher, subject,
               appeared, passed, failed, failed_only, scored_35]
        df2.loc[len(df2)] = new
        df2.to_csv(FILE, index=False)
        st.success("Saved successfully")

st.dataframe(df2, use_container_width=True)

if not df2.empty:
    st.download_button("Download Excel", df2.to_csv(index=False).encode(),
                       "result.csv", "text/csv")
