import streamlit as st

school_login = ("GHSS K.PUDUKOTTAI", "1234")

subjects_tuple = {
    "Computer Maths": ("Tamil", "English", "Maths", "Physics", "Chemistry", "Computer"),
    "Bio Maths": ("Tamil", "English", "Maths", "Physics", "Chemistry", "Biology"),
    "Bio Computer": ("Tamil", "English", "Physics", "Chemistry", "Computer", "Biology")
}

marks_list = {
    "Computer Maths": [98, 95, 100, 97, 96, 99],
    "Bio Maths": [97, 94, 99, 96, 98, 99],
    "Bio Computer": [96, 93, 95, 97, 98, 99]
}

student_count = {
    "Computer Maths": 24,
    "Bio Maths": 16,
    "Bio Computer": 12
}

teachers_list = {
    "Computer Maths": ["Tamil - Anusiya Mam", "English - Akilandeswari Mam", "Maths - Pon Sangeetha Mam", "Physics - Infant Amala Seli Mam", "Chemistry - Thanga Latha Mam", "Computer Science - Revathi Mam"],
    "Bio Maths": ["Tamil - Anusiya Mam", "English - Akilandeswari Mam", "Maths - Pon Sangeetha Mam", "Physics - Infant Amala Seli Mam", "Chemistry - Thanga Latha Mam", "Biology - Siva Kumar Sir"],
    "Bio Computer": ["Tamil - Anusiya Mam", "English - Akilandeswari Mam", "Physics - Infant Amala Seli Mam", "Chemistry - Thanga Latha Mam", "Computer Science - Revathi Mam", "Biology - Siva Kumar Sir"]
}

exam_timetable = {
    "Computer Maths": ["Mar 03 - Tamil", "Mar 08 - English", "Mar 12 - Chemistry", "Mar 15 - Computer Science", "Mar 23 - Physics", "Mar 29 - Maths"],
    "Bio Maths": ["Mar 03 - Tamil", "Mar 08 - English", "Mar 12 - Chemistry", "Mar 19 - Biology", "Mar 23 - Physics", "Mar 29 - Maths"],
    "Bio Computer": ["Mar 03 - Tamil", "Mar 08 - English", "Mar 12 - Chemistry", "Mar 15 - Computer Science", "Mar 19 - Biology", "Mar 23 - Physics"]
}

practical_timetable = {
    "Computer Maths": ["Feb 08 to Feb 18 - Physics, Chemistry, Computer Science Practical"],
    "Bio Maths": ["Feb 08 to Feb 18 - Physics, Chemistry, Biology Practical"],
    "Bio Computer": ["Feb 08 to Feb 18 - Physics, Chemistry, Computer Science, Biology Practical"]
}

courses_list = ["Computer Maths", "Bio Maths", "Bio Computer"]

st.title("KPK PRIDE")
st.write("GHSS K.Pudukottai - Namma Perumai")

try:
    st.image("school.jpg", caption="GHSS K.Pudukottai - Our Pride", use_container_width=True)
except:
    st.write("School Photo Inga Varum - school.jpg nu photo va upload pannunga")

st.info("Head Master: Lakshmanan Sir")
st.warning("NOTICE: 12th Public Exam Mar 03, 2027 la Start! Practical Feb 08 to Feb 18!")

school_name = st.text_input("School Name")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if school_name == school_login[0] and password == school_login[1]:
        st.success(f"Welcome {school_name} !")
        st.write(f"Total Students: 52  |  Computer Maths: 24 | Bio Maths: 16 | Bio Computer: 12")
        
        st.header("Group Select Pannu")
        selected = st.selectbox("Group", courses_list)
        
        st.info(f"{selected} la Total Students: {student_count[selected]}")

        st.subheader(f"{selected} - Highest Marks")
        subjects = subjects_tuple[selected]
        marks = marks_list[selected]

        for i in range(len(subjects)):
            st.write(f"{subjects[i]} - Highest Mark: {marks[i]}")

        average = sum(marks) / len(marks)
        st.success(f"{selected} Group Average Highest Mark: {average:.2f}")

        st.header("Teachers List")
        st.write("All Teachers are Qualified Teachers")
        for teacher in teachers_list[selected]:
            st.write(f"{teacher}")

        st.header("Public Exam Time Table - Theory")
        for exam in exam_timetable[selected]:
            st.write(f"{exam}")

        st.header("Practical Exam Time Table")
        for practical in practical_timetable[selected]:
            st.write(f"{practical}")
        st.write("Practical Time: School la solluvaanga")

    else:
        st.error("School Name illa Password thappu!")
