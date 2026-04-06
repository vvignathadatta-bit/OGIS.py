import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 🎯 Title
# -----------------------------
st.title("🚀 OGIS - Opportunity Gap Intelligence System")
st.write("Compare your skills with industry job requirements")

# -----------------------------
# 📊 Job Dataset
# -----------------------------
data = {
    "Job Role": ["Data Scientist", "Software Engineer", "Data Analyst"],
    "Skills": [
        ["Python", "SQL", "Machine Learning", "Statistics"],
        ["Java", "DSA", "OOP", "Git"],
        ["Excel", "SQL", "Python", "Power BI"]
    ]
}

df = pd.DataFrame(data)

# -----------------------------
# 🧠 User Input
# -----------------------------
user_input = st.text_input("Enter your skills (comma separated):")

if user_input:

    user_skills = [skill.strip().title() for skill in user_input.split(",")]

    results = []

    # -----------------------------
    # 🔍 Compare all jobs
    # -----------------------------
    for i in range(len(df)):
        job = df.loc[i, "Job Role"]
        req_skills = [skill.title() for skill in df.loc[i, "Skills"]]

        matched = list(set(user_skills) & set(req_skills))
        missing = list(set(req_skills) - set(user_skills))

        match_percent = (len(matched) / len(req_skills)) * 100

        results.append((job, match_percent, matched, missing))

    # -----------------------------
    # 📊 Sort by Match %
    # -----------------------------
    results = sorted(results, key=lambda x: x[1], reverse=True)

    # -----------------------------
    # 🏆 Best Job
    # -----------------------------
    best_job, best_match, best_matched, best_missing = results[0]

    st.subheader("🏆 Best Suitable Job")
    st.write(f"🎯 {best_job}")
    st.write(f"✅ Match: {round(best_match,2)}%")

    st.write("✔️ Skills You Have:", best_matched)
    st.write("❌ Missing Skills:", best_missing)

    # -----------------------------
    # 📊 Pie Chart for Best Job
    # -----------------------------
    st.subheader("📊 Skill Match Visualization")

    values = np.array([len(best_matched), len(best_missing)])
    labels = ["Matched", "Missing"]

    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct="%1.1f%%")

    st.pyplot(fig)

    # -----------------------------
    # 📋 All Job Matches
    # -----------------------------
    st.subheader("📋 All Job Matches")

    for job, match_percent, matched, missing in results:
        st.write("----------------------------------")
        st.write(f"🎯 Job Role: {job}")
        st.write(f"✅ Match: {round(match_percent,2)}%")
        st.write(f"✔️ Matched Skills: {matched}")
        st.write(f"❌ Missing Skills: {missing}")

    # -----------------------------
    # 💡 Suggestion
    # -----------------------------
    if len(best_missing) > 0:
        st.info("💡 Learn the missing skills to improve your job match.")
    else:
        st.success("🔥 Perfect match! You are job ready!")

else:
    st.warning("⚠️ Please enter your skills to continue.")