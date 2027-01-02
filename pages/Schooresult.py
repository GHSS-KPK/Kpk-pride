import streamlit as st
import pandas as pd
import os
import io

st.set_page_config(page_title="KPK Pride", page_icon="🏫", layout="wide")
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
