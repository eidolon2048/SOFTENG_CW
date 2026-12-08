"""Streamlit trial (Coursework 1 tool exploration).

Checks that Streamlit + pandas + openpyxl + Plotly can:
  1. read the OfS NSS spreadsheet,
  2. keep only Faculty of Technology subjects (CAH07, CAH09, CAH10, CAH11),
  3. show theme positivity for one subject as a bar chart.

Run:  streamlit run trials/streamlit_trial.py
The file path comes from the NSS_FILE environment variable, or the default below.
"""
import os
import time

import pandas as pd
import plotly.express as px
import streamlit as st

NSS_FILE = os.environ.get("NSS_FILE", "data/NSS26_Summary_Taught_All_modes.xlsx")
FACULTY_CAH = ("CAH07", "CAH09", "CAH10", "CAH11")


@st.cache_data
def load_subjects(path: str) -> tuple[pd.DataFrame, float]:
    start = time.perf_counter()
    df = pd.read_excel(path, sheet_name="CAH_level_3", header=3)
    df = df[df["Subject code"].str.startswith(FACULTY_CAH)]
    return df, time.perf_counter() - start


st.title("Trial: NSS theme positivity")

if not os.path.exists(NSS_FILE):
    st.error(f"NSS file not found: {NSS_FILE}. Set NSS_FILE or copy the file there.")
    st.stop()

df, seconds = load_subjects(NSS_FILE)
st.caption(f"Loaded {len(df):,} Faculty of Technology rows in {seconds:.2f} s")

subjects = sorted(df["Subject"].unique())
subject = st.selectbox("Subject", subjects, index=subjects.index("Software engineering") if "Software engineering" in subjects else 0)
level = st.selectbox("Level of study", sorted(df["Level of study"].unique()))

themes = df[
    (df["Subject"] == subject)
    & (df["Level of study"] == level)
    & (df["Question"].str.startswith("Theme"))
][["Question", "Positivity measure (%)", "Benchmark (%)"]]

if themes.empty:
    st.warning("No published results for this subject and level.")
else:
    themes["Theme"] = themes["Question"].str.replace(r"^Theme \d+: ", "", regex=True)
    fig = px.bar(themes, x="Positivity measure (%)", y="Theme", orientation="h",
                 range_x=[50, 100], text="Positivity measure (%)",
                 title=f"{subject} – theme positivity (NSS 2026, {level})")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(themes[["Theme", "Positivity measure (%)", "Benchmark (%)"]], hide_index=True)
