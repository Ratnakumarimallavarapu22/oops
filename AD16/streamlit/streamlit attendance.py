import streamlit as st
import pandas as pd
from datetime import datetime
import os
from io import BytesIO

# Page Setup
st.set_page_config(
    page_title="Attendance Management System",
    page_icon="📋",
    layout="wide"
)

# CSV File
FILE_NAME = "attendance.csv"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Employee ID",
        "Employee Name",
        "Date",
        "Check In",
        "Check Out",
        "Working Hours"
    ])
    df.to_csv(FILE_NAME, index=False)


# Functions
def load_data():
    return pd.read_csv(FILE_NAME)


def save_data(df):
    df.to_csv(FILE_NAME, index=False)


def calculate_hours(check_in, check_out):
    try:
        start = datetime.strptime(check_in, "%H:%M")
        end = datetime.strptime(check_out, "%H:%M")

        diff = end - start
        return round(diff.total_seconds() / 3600, 2)

    except:
        return 0


def create_excel(df):
    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Attendance")

    return output.getvalue()


# Title
st.title("📋 Attendance Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Mark Attendance", "View Attendance"]
)

# Attendance Entry
if menu == "Mark Attendance":

    st.subheader("Employee Attendance")

    with st.form("attendance_form"):

        emp_id = st.text_input("Employee ID")
        emp_name = st.text_input("Employee Name")

        col1, col2 = st.columns(2)

        with col1:
            check_in = st.time_input("Check In")

        with col2:
            check_out = st.time_input("Check Out")

        submit = st.form_submit_button("Save Attendance")

        if submit:

            if emp_id and emp_name:

                date = datetime.now().strftime("%Y-%m-%d")

                check_in_str = check_in.strftime("%H:%M")
                check_out_str = check_out.strftime("%H:%M")

                hours = calculate_hours(
                    check_in_str,
                    check_out_str
                )

                new_data = {
                    "Employee ID": emp_id,
                    "Employee Name": emp_name,
                    "Date": date,
                    "Check In": check_in_str,
                    "Check Out": check_out_str,
                    "Working Hours": hours
                }

                df = load_data()

                df = pd.concat(
                    [df, pd.DataFrame([new_data])],
                    ignore_index=True
                )

                save_data(df)

                st.success("Attendance Saved Successfully")

            else:
                st.error("Please fill all fields")

# Attendance Records
elif menu == "View Attendance":

    st.subheader("Attendance Records")

    df = load_data()

    if not df.empty:

        search = st.text_input(
            "Search Employee Name"
        )

        if search:
            df = df[
                df["Employee Name"]
                .str.contains(search, case=False)
            ]

        st.dataframe(
            df,
            use_container_width=True
        )

        st.metric(
            "Total Attendance Records",
            len(df)
        )

        excel_file = create_excel(df)

        st.download_button(
            label="📥 Download Excel Report",
            data=excel_file,
            file_name="attendance_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.warning("No Attendance Records Found")