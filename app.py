import pandas as pd
import streamlit as st

import database as db
from matcher import all_skills, extract_skills, read_pdf, recommend

st.set_page_config(page_title="Job Seeker System")
st.title("Internship and Fresher Job Seeker System")

jobs = pd.read_csv("jobs.csv")
db.init()

tab1, tab2, tab3 = st.tabs(["Resume match", "All jobs", "My applications"])

with tab1:
    file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    if file:
        try:
            skills = extract_skills(read_pdf(file), all_skills(jobs))
        except Exception:
            skills = []
            st.error("Could not read this PDF. Try another file.")
        if skills:
            st.write("**Your skills:**", ", ".join(skills))
            st.subheader("Top matching jobs")
            for _, job in recommend(skills, jobs).iterrows():
                st.write(f"**{job.title}**, {job.company} ({job.location}): {job.match}% match")
                st.caption(f"Missing skills: {job.missing or 'none'}")
        else:
            st.warning("No known skills found. Use a text-based PDF, not a scanned image.")

with tab2:
    kind = st.selectbox("Job type", ["All", "Internship", "Fresher"])
    shown = jobs if kind == "All" else jobs[jobs["type"] == kind]
    st.dataframe(shown, hide_index=True)

with tab3:
    names = {f"{j.title}, {j.company}": j for j in jobs.itertuples()}
    job = names[st.selectbox("Job", list(names))]
    status = st.selectbox("Status", db.STATUSES)
    if st.button("Save status"):
        db.save(job.job_id, job.title, job.company, status)
        st.success("Status saved")

    rows = db.get_all()
    if rows:
        st.dataframe(pd.DataFrame(rows, columns=["ID", "Title", "Company", "Status"]),
                     hide_index=True)
    else:
        st.info("No applications yet. Pick a job and save its status.")
