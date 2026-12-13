import streamlit as st

st.set_page_config(page_title="KPK PRIDE", page_icon="🏫")
st.title("🏫 GHSS KPK - KPK PRIDE")
st.write("Welcome to our School App!")

menu = st.sidebar.selectbox("Menu", ["Home", "Teachers", "Timetable", "Students"])

if menu == "Home":
    st.header("Welcome to GHSS KPK")
    st.write("Namadhu Palli - Namadhu Perumai!")
    st.write("KPK PRIDE - Learn, Grow, Shine")

elif menu == "Teachers":
    st.header("Our Teachers")
    st.write("1. Head Master")
    st.write("2. Tamil Teacher")
    st.write("3. English Teacher")
    st.write("4. Maths Teacher")
    st.write("5. Science Teacher")

elif menu == "Timetable":
    st.header("Class Timetable")
    st.table({
        "Day": ["Monday", "Tuesday", "Wednesday"],
        "1st Period": ["Tamil", "English", "Maths"],
        "2nd Period": ["Maths", "Science", "Tamil"]
    })

elif menu == "Students":
    st.header("Students Corner")
    st.write("Total Students: 500+")
    st.write("Classes: 6th to 12th")
