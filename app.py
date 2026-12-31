import streamlit as st
import pandas as pd
import random
import os
import io
from datetime import date

st.set_page_config(page_title="KPK Pride", page_icon="🏫", layout="wide")
today = date.today()

# =================================================
# WHATSAPP STYLE TOP NAVIGATION
# =================================================
st.title("GHSS KPK - Kalvi Siragu")

tab = st.radio(
    "Navigation",
    ["Chats", "Status", "Community"],
    horizontal=True,
    label_visibility="collapsed"
)
st.divider()

# =================================================
# 1. CHATS TAB
# =================================================
if tab == "Chats":
    st.subheader("Chats")
    col_list, col_chat = st.columns([1, 2])

    with col_list:
        group = st.radio(
            "Select Group",
            ["Computer Maths", "Bio Maths", "Bio Computer", "Teachers Group", "10th Class"]
        )
        st.caption("52 Students Online")

    with col_chat:
        st.markdown(f"### {group}")
        st.caption("Messages are saved for this session only")

        if "messages" not in st.session_state:
            st.session_state.messages = {
                "Computer Maths": [
                    ("Teacher", "Tomorrow Maths Exam at 10 AM"),
                    ("Student", "Ok Sir, Ready Sir"),
                ],
                "Bio Maths": [
                    ("Teacher", "Biology Practical Tomorrow"),
                ],
                "Bio Computer": [
                    ("Teacher", "Computer Practical on Monday"),
                ],
                "Teachers Group": [
                    ("Head Master", "Meeting at 4 PM Today"),
                ],
                "10th Class": [
                    ("Teacher", "Submit Homework Tomorrow"),
                ]
            }

        for sender, msg in st.session_state.messages.get(group, []):
            if sender == "Teacher" or sender == "Head Master":
                st.chat_message("assistant").write(f"**{sender}:** {msg}")
            else:
                st.chat_message("user").write(f"**{sender}:** {msg}")

        new_msg = st.chat_input(f"Message to {group}")
        if new_msg:
            if group not in st.session_state.messages:
                st.session_state.messages[group] = []
            st.session_state.messages[group].append(("You", new_msg))
            st.rerun()

# =================================================
# 2. STATUS TAB
# =================================================
elif tab == "Status":
    st.subheader("Status")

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
    todays_quote = random.choice(quotes)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**My Status**")
        st.success(f"Today Motivation: {todays_quote}")
        if st.button("Add New Status"):
            st.info("Status Added Successfully")
    with c2:
        st.markdown("**School Status**")
        st.info("Public Exam 2027 - Time Table Released")
        st.info("Practical Exam Starts on 20 January 2026")
    with c3:
        st.markdown("**Exam Countdown**")
        first_exam = date(2027, 3, 3)
        left = (first_exam - today).days
        st.metric("12th Exam Starts In", f"{left} Days")
        st.progress(min(100, max(0, 100 - left)) / 100)

    st.divider()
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

# =================================================
# 3. COMMUNITY TAB
# =================================================
elif tab == "Community":
    st.subheader("Community")

    community_menu = st.selectbox(
        "Select Community Section",
        ["All Groups", "Group Details", "Result Entry"]
    )

    if community_menu == "All Groups":
        st.markdown("### School Community - All Groups")
        g1, g2, g3 = st.columns(3)
        with g1:
            st.info("**Computer Maths**\n\n24 Students\n\n6 Subjects")
        with g2:
            st.info("**Bio Maths**\n\n16 Students\n\n6 Subjects")
        with g3:
            st.info("**Bio Computer**\n\n12 Students\n\n6 Subjects")
        st.divider()
        st.markdown("### Announcements")
        st.warning("Announcement: School Meeting on Monday 10 AM")
        st.warning("Announcement: All Students Must Bring Hall Ticket")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Students", "52")
        c2.metric("Teaching Staff", "18")
        c3.metric("Last Year Result", "92%")

    elif community_menu == "Group Details":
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
        st.subheader(f"{selected} - Subjects")
        st.write(subjects_tuple[selected])
        df = pd.DataFrame({"Subject": subjects_tuple[selected], "Marks": marks_list[selected]})
        st.bar_chart(df.set_index("Subject"))
        st.table(df)

    elif community_menu == "Result Entry":
        # =================================================
        # YOUR RESULT ENTRY CODE - ADDED AS IT IS
        # =================================================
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
