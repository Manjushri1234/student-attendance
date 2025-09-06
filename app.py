import streamlit as st
import pandas as pd
from datetime import datetime

# --- Admin Credentials ---
ADMIN_USERNAME = "manjushri"
ADMIN_PASSWORD = "12345"   # change this to your password

# --- Initialize Session State ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "attendance" not in st.session_state:
    st.session_state.attendance = pd.DataFrame(columns=["Name", "Status", "Date", "Time"])

# --- Login Page ---
if not st.session_state.logged_in:
    st.title("🔑 Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            st.session_state.logged_in = True
            st.success("✅ Login Successful!")
            st.rerun()
        else:
            st.error("❌ Invalid Username or Password")

# --- Attendance Page (After Login) ---
else:
    st.title("📘 Student Attendance System")

    menu = st.sidebar.radio("Menu", ["Mark Attendance", "View Attendance", "Logout"])

    # --- Mark Attendance ---
    if menu == "Mark Attendance":
        st.subheader("📝 Mark Attendance")

        name = st.text_input("Enter Student Name")
        status = st.radio("Attendance Status", ["Present", "Absent"])

        if st.button("Save Attendance"):
            if name.strip() == "":
                st.warning("⚠️ Please enter a student name")
            else:
                now = datetime.now()
                date_str = now.strftime("%Y-%m-%d")
                time_str = now.strftime("%H:%M:%S")

                # Avoid duplicate entries for same student on same day
                existing = st.session_state.attendance[
                    (st.session_state.attendance["Name"] == name) &
                    (st.session_state.attendance["Date"] == date_str)
                ]

                if not existing.empty:
                    st.warning(f"⚠️ Attendance for {name} already marked today!")
                else:
                    new_entry = {"Name": name, "Status": status, "Date": date_str, "Time": time_str}
                    st.session_state.attendance = pd.concat(
                        [st.session_state.attendance, pd.DataFrame([new_entry])],
                        ignore_index=True
                    )
                    st.success(f"✅ Attendance marked for {name} as {status}")

    # --- View Attendance ---
    elif menu == "View Attendance":
        st.subheader("📊 Attendance Records")
        if st.session_state.attendance.empty:
            st.info("ℹ️ No attendance records yet.")
        else:
            st.dataframe(st.session_state.attendance)

            # Download option
            csv = st.session_state.attendance.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Attendance CSV",
                data=csv,
                file_name="attendance_records.csv",
                mime="text/csv"
            )

    # --- Logout ---
    elif menu == "Logout":
        st.session_state.logged_in = False
        st.success("✅ Logged out successfully!")
        st.rerun()
