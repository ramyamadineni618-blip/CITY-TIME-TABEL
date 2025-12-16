"""
Class Timetable Application
High-level Streamlit implementation
Author: Senior Python Developer
"""

import streamlit as st
import pandas as pd
from datetime import date
import os

# -----------------------------
# Configuration
# -----------------------------
DATA_FILE = "class_timetable.csv"

# -----------------------------
# Data Layer
# -----------------------------
def initialize_storage():
    """Create storage file if not exists"""
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=[
            "Date",
            "Day",
            "Class Number",
            "Subject"
        ])
        df.to_csv(DATA_FILE, index=False)


def load_timetable():
    """Load timetable data"""
    return pd.read_csv(DATA_FILE)


def save_class_entry(entry: dict):
    """Persist a class entry"""
    df = load_timetable()
    df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)


# -----------------------------
# Business Logic
# -----------------------------
def get_day_name(selected_date):
    """Return day name from date"""
    return selected_date.strftime("%A")


# -----------------------------
# UI Layer
# -----------------------------
def render_header():
    st.set_page_config(page_title="Class Timetable", layout="centered")
    st.title("📅 Class Timetable System")
    st.caption("Simple | Clean | Scalable")


def render_class_form():
    st.subheader("Add Class Schedule")

    with st.form("class_form"):
        selected_date = st.date_input("Class Date", date.today())
        day_name = get_day_name(selected_date)

        number_of_classes = st.number_input(
            "Number of Classes for the Day",
            min_value=1,
            max_value=10,
            step=1
        )

        subject = st.text_input("Subject Name")

        submit = st.form_submit_button("Save Class")

        if submit:
            entry = {
                "Date": selected_date,
                "Day": day_name,
                "Class Number": number_of_classes,
                "Subject": subject
            }
            save_class_entry(entry)
            st.success("✅ Class timetable saved successfully")


def render_timetable_view():
    st.subheader("📊 Timetable Overview")
    df = load_timetable()

    if df.empty:
        st.info("No class timetable available")
    else:
        st.dataframe(df, use_container_width=True)


# -----------------------------
# Main Application
# -----------------------------
def main():
    initialize_storage()
    render_header()
    render_class_form()
    render_timetable_view()


if __name__ == "__main__":
    main()
