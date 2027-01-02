import streamlit as st
import pandas as pd
import random
import io
from datetime import date

st.set_page_config(page_title="KPK Pride", page_icon="🏫", layout="wide")
today = date.today()

# ===== SIDEBAR - KALVI SIRAGU =====
with st.sidebar:
    st.title("🏫 KALVI SIRAGU")
    st.caption("GHSS KPK - School App")
    st.divider()
    # Daily Motivation - UN CODE YE DA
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
    st.subheader("✨ Daily Motivation")
    st.info(random.choice(quotes))

    st.divider()
    menu = st.radio("MENU", [
        "🏠 Home",
        "👨‍🎓 Groups",
        "📝 Public Exam",
        "✍️ Result Entry"
    ])

st.title("GHSS KPK - Kalvi Siragu")

# =================================================
# 1. HOME
# =================================================
if menu == "🏠 Home":
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Students", "52")
    c2.metric("Teaching Staff", "18")
    c3.metric("Last Year Result", "92%")
    st.divider()
    st.subheader("Daily Motivation")
    # Home la yum same quote varum - date wise same ah irukum
    random.seed(today.toordinal())
    st.info(random.choice(quotes))
    st.success("Left sidebar la Groups / Public Exam / Result Entry ah click pannu da")

# =================================================
# 2. PUBLIC EXAM
# =================================================
elif menu == "📝 Public Exam":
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
# 3. GROUPS - UN CODE FULL AH
# =================================================
elif menu == "👨‍🎓 Groups":
    st.title("Groups")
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
    st.info(f"Total Students in {selected}: {total_students[selected]}")
    st.subheader(f"{selected} - Subjects")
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
# 4. RESULT ENTRY - UN CODE AS IT IS
# =================================================
elif menu == "✍️ Result Entry":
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
            ws = writer.sheets["Result"]
            for col in ws.columns:
                ws.column_dimensions[col[0].column_letter].width = 18
        st.download_button("Download Excel", output.getvalue(), "result.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
