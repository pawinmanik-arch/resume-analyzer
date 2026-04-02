import streamlit as st
from analyzer import calculate_match, find_missing_skills, find_present_skills

st.set_page_config(page_title="Resume Analyzer", layout="centered")

# ---------- SESSION STATE ----------
if "page" not in st.session_state:
    st.session_state.page = "input"

if "resume" not in st.session_state:
    st.session_state.resume = ""

if "job_description" not in st.session_state:
    st.session_state.job_description = ""

# ---------- PAGE 1: INPUT ----------
if st.session_state.page == "input":

    st.title("🧠 Resume Skill Gap Analyzer")
    st.markdown("Step 1: Provide your resume and job description")

    st.divider()

    # -------- INPUT METHOD --------
    input_method = st.radio(
        "Choose Resume Input Method:",
        ["Paste Text", "Upload File"]
    )

    # -------- TEXT INPUT --------
    if input_method == "Paste Text":
        st.session_state.resume = st.text_area(
            "Paste your Resume",
            value=st.session_state.resume,
            height=200
        )

    # -------- FILE INPUT --------
    elif input_method == "Upload File":
        uploaded_file = st.file_uploader("Upload your resume (.txt)", type=["txt"])
        if uploaded_file is not None:
            st.session_state.resume = uploaded_file.read().decode("utf-8")
            st.success("File uploaded successfully!")

    # -------- JOB DESCRIPTION --------
    st.session_state.job_description = st.text_area(
        "Paste Job Description",
        value=st.session_state.job_description,
        height=200
    )

    st.divider()

    # -------- ANALYZE BUTTON --------
    if st.button("Analyze Resume"):

        if st.session_state.resume and st.session_state.job_description:
            st.session_state.page = "result"
            st.rerun()
        else:
            st.warning("Please provide both resume and job description")

# ---------- PAGE 2: RESULT ----------
elif st.session_state.page == "result":

    st.title("Analysis Result")

    resume = st.session_state.resume
    job_description = st.session_state.job_description

    #  FIXED HERE
    score = calculate_match(resume, job_description)
    present = find_present_skills(resume, job_description)
    missing = find_missing_skills(resume, job_description)

    # -------- MATCH SCORE --------
    st.subheader("Match Score")
    st.progress(int(score))

    if score > 75:
        st.success(f"Excellent Match: {score}%")
    elif score > 50:
        st.info(f"Good Match: {score}%")
    else:
        st.error(f"Low Match: {score}%")

    st.divider()

    # -------- SKILLS --------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Skills You Have")
        if present:
            for skill in present:
                st.markdown(f"<span style='color:green'>✔ {skill}</span>", unsafe_allow_html=True)
        else:
            st.write("No matching skills found")

    with col2:
        st.subheader("Missing Skills")
        if missing:
            for skill in missing:
                st.markdown(f"<span style='color:red'>✘ {skill}</span>", unsafe_allow_html=True)
        else:
            st.write("You're all set!")

    st.divider()

    # -------- SUGGESTIONS --------
    st.subheader("Suggestions")

    if "sql" in missing:
        st.write("Learn SQL for data-related roles")
    if "deep learning" in missing:
        st.write("Explore Deep Learning (TensorFlow/PyTorch)")
    if "communication" in missing:
        st.write("Improve communication skills")
    if "power bi" in missing:
        st.write("Learn Power BI")

    if not missing:
        st.success("Your resume matches well! Keep applying!")

    st.divider()

    # -------- BACK BUTTON --------
    if st.button("Go Back"):
        st.session_state.page = "input"
        st.rerun()