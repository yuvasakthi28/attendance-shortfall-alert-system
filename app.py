import os
import math
import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# 1. Load your secret API key from .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")


st.set_page_config(page_title="Attendance Shortfall Alert System", layout="wide")
st.title("📊 Attendance Shortfall Alert System")

if not api_key:
    st.error("GROQ_API_KEY not found! Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)
MODEL_NAME = "openai/gpt-oss-20b"


# 2. Exact Math Formula (Python does the math, NEVER the AI)
def calculate_shortfall(row):
    held = row["classes_held"]
    attended = row["classes_attended"]
    remaining = row["remaining_classes"]

    if held == 0:
        att_pct = 0.0
    else:
        att_pct = round((attended / held) * 100, 2)

    if att_pct >= 75.0:
        needed = 0
        status = "Safe"
    else:
        # Formula: x = ceil(3 * held - 4 * attended)
        needed = max(0, math.ceil(3 * held - 4 * attended))
        if needed <= remaining:
            status = "Recoverable"
        else:
            status = "Not recoverable"

    return pd.Series([att_pct, needed, status])

# 3. Helper Function to Talk to Groq AI
def generate_ai_message(prompt_text):
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful academic advisor. Use a supportive, polite, non-threatening tone. Always quote the exact numbers provided."
                },
                {"role": "user", "content": prompt_text}
            ],
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ API Error: {str(e)}"

# 4. Upload CSV File
uploaded_file = st.file_uploader("Upload your attendance.csv file", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception:
        st.error("Could not read the CSV file. Please upload a valid file.")
        st.stop()

    required_cols = {"student_id", "section", "subject", "classes_held", "classes_attended", "remaining_classes"}
    if df.empty or not required_cols.issubset(df.columns):
        st.error(f"Invalid CSV! Make sure it has these columns: {', '.join(required_cols)}")
        st.stop()

    # Run the math calculation on every row
    df[["attendance_%", "classes_needed", "status"]] = df.apply(calculate_shortfall, axis=1)
    at_risk_df = df[df["status"] != "Safe"].copy()

    st.subheader("📋 Full Attendance Calculation")
    st.dataframe(df.head(10))

    st.subheader("⚠️ At-Risk Students (Below 75%)")
    if at_risk_df.empty:
        st.success("Great news! Every student has 75% or higher attendance.")
    else:
        st.dataframe(at_risk_df)

        # Download At-Risk CSV Button
        csv_data = at_risk_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download At-Risk Students CSV",
            data=csv_data,
            file_name="at_risk_students.csv",
            mime="text/csv"
        )

        # 5. AI Message Generator Section
        st.divider()
        st.subheader("✉️ Generate AI Alert Messages")

        selected_id = st.selectbox("Choose an At-Risk Student ID:", at_risk_df["student_id"].unique())
        student = at_risk_df[at_risk_df["student_id"] == selected_id].iloc[0]

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Draft Student Alert"):
                prompt = (
                    f"Write a short, supportive alert to student {student['student_id']} for {student['subject']}. "
                    f"Current attendance: {student['attendance_%']}%. Status: {student['status']}. "
                    f"Exact additional classes needed to reach 75%: {student['classes_needed']} out of {student['remaining_classes']} remaining classes. "
                    f"Do not threaten. Quote these exact numbers."
                )
                with st.spinner("Drafting student alert..."):
                    st.info(generate_ai_message(prompt))

        with col2:
            if st.button("Draft Parent Message"):
                prompt = (
                    f"Write a polite, formal message to the parent of student {student['student_id']} regarding {student['subject']}. "
                    f"Current attendance: {student['attendance_%']}%. Status: {student['status']}. "
                    f"Exact classes needed to reach 75%: {student['classes_needed']} (Remaining classes: {student['remaining_classes']}). "
                    f"Do not ask for or include personal contact info. Quote these exact numbers."
                )
                with st.spinner("Drafting parent message..."):
                    st.info(generate_ai_message(prompt))

        # 6. HOD Section Summary
        st.divider()
        st.subheader("🏫 HOD Section Summary")
        selected_section = st.selectbox("Choose Section:", df["section"].unique())
        if st.button("Generate HOD Summary"):
            sec_df = df[df["section"] == selected_section]
            total = len(sec_df)
            recoverable = len(sec_df[sec_df["status"] == "Recoverable"])
            not_recoverable = len(sec_df[sec_df["status"] == "Not recoverable"])
            avg_att = round(sec_df["attendance_%"].mean(), 2)

            hod_prompt = (
                f"Write a brief executive summary for the Head of Department (HOD) for Section {selected_section}. "
                f"Total records: {total}, Average Attendance: {avg_att}%, "
                f"Recoverable at-risk students: {recoverable}, Not recoverable students: {not_recoverable}. "
                f"Quote these exact numbers professionally."
            )
            with st.spinner("Generating HOD summary..."):
                st.success(generate_ai_message(hod_prompt))

