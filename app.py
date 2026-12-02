import streamlit as st
import pandas as pd

from recommendation_engine import recommend_careers
from skill_gap_analyzer import analyze_skill_gap
from career_roadmap import get_career_roadmap


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AI Career Recommendation System",
    page_icon="🚀",
    layout="wide"
)


# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080d1c, #101b38, #142b55);
    color: white;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #172554, #1d4ed8, #2563eb);
    padding: 38px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: #e0e7ff;
    font-size: 17px;
}

.feature-card {
    background: linear-gradient(135deg, #172554, #1e40af);
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    border: 1px solid #3b82f6;
    min-height: 100px;
    margin-bottom: 12px;
}

.result-card {
    background: #14213d;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #31558a;
    margin-bottom: 15px;
}

.best-card {
    background: linear-gradient(120deg, #075985, #1d4ed8);
    padding: 22px;
    border-radius: 15px;
    margin: 15px 0;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.title("🚀 AI Career Advisor")
st.sidebar.caption("Find the right career for your future")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Career Analysis", "About Project", "About Me"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Discover suitable career paths using your skills and interests."
)


# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🚀 AI Career Recommendation System</h1>
        <h2>Discover Your Future Career</h2>
        <p>Find the right career based on your skills, interests and education.</p>
    </div>
    """, unsafe_allow_html=True)

    st.header("👋 Welcome to AI Career Advisor!")

    st.write(
        "Choosing the right career is an important decision. "
        "This system helps students explore suitable career paths "
        "and understand the skills required for their future."
    )

    st.markdown("## ✨ What Our System Offers")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
        🎯 <b>Personalized Career Recommendations</b>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
        📊 <b>Career Matching Comparison</b>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
        🧠 <b>Skill Gap Analysis</b>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
        🗺️ <b>Career Learning Roadmap</b>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.header("⚙️ How It Works")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.subheader("1. Profile")
        st.write("Enter your education, skills and interests.")

    with c2:
        st.subheader("2. Analysis")
        st.write("The system analyzes your profile and matches careers.")

    with c3:
        st.subheader("3. Results")
        st.write("Explore career recommendations and your learning roadmap.")

    st.divider()

    st.info("Open Career Analysis from the sidebar to start your career journey.")


# ----------------------------------
# CAREER ANALYSIS PAGE
# ----------------------------------

elif page == "Career Analysis":

    st.title("🔎 Career Analysis")

    st.write("Enter your details to discover suitable career opportunities.")

    education_options = [
        "B.Tech CSE",
        "B.Tech CSE (AI/ML)",
        "BCA",
        "MCA",
        "B.Sc Computer Science",
        "Diploma",
        "Other"
    ]

    skill_options = [
        "Python",
        "Java",
        "C++",
        "C",
        "HTML",
        "CSS",
        "JavaScript",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Data Science",
        "Statistics",
        "NumPy",
        "Pandas",
        "Data Visualization",
        "Communication",
        "Problem Solving",
        "Cyber Security",
        "Networking",
        "React"
    ]

    interest_options = [
        "Artificial Intelligence",
        "Machine Learning",
        "Data Analysis",
        "Software Development",
        "Web Development",
        "App Development",
        "Cyber Security",
        "Cloud Computing",
        "Research",
        "Problem Solving"
    ]

    with st.form("career_form"):

        name = st.text_input("Enter Your Name")

        education = st.selectbox(
            "Select Your Education",
            education_options
        )

        student_skills = st.multiselect(
            "Select Your Skills",
            skill_options
        )

        interests = st.multiselect(
            "Select Your Interests",
            interest_options
        )

        submitted = st.form_submit_button(
            "🚀 Analyze My Career",
            use_container_width=True
        )

    if submitted:

        if not name.strip():
            st.warning("Please enter your name.")

        elif not student_skills:
            st.warning("Please select at least one skill.")

        elif not interests:
            st.warning("Please select at least one interest.")

        else:

            try:

                # Recommendation function takes TWO arguments
                recommendations = recommend_careers(
                    student_skills,
                    interests
                )

                if not recommendations:
                    st.warning("No career recommendations were found.")
                    st.stop()

                # Sort recommendations by matching score
                recommendations = sorted(
                    recommendations,
                    key=lambda x: float(x["match_score"]),
                    reverse=True
                )

                best_career = recommendations[0]

                st.session_state["analysis_done"] = True
                st.session_state["student_name"] = name
                st.session_state["education"] = education
                st.session_state["student_skills"] = student_skills
                st.session_state["interests"] = interests
                st.session_state["recommendations"] = recommendations
                st.session_state["best_career"] = best_career

            except Exception as e:
                st.error(f"Career analysis failed: {e}")

    # ----------------------------------
    # DISPLAY RESULTS
    # ----------------------------------

    if st.session_state.get("analysis_done", False):

        recommendations = st.session_state["recommendations"]
        best_career = st.session_state["best_career"]
        student_skills = st.session_state["student_skills"]

        st.divider()

        st.success(
            f"Hello, {st.session_state['student_name']}! "
            "Your Career Analysis is Complete!"
        )

        st.header("🏆 Top Career Recommendations")

        columns = st.columns(min(3, len(recommendations)))

        for index, career in enumerate(recommendations[:3]):

            score = float(career["match_score"])

            with columns[index]:

                st.markdown(
                    f"""
                    <div class="result-card">
                    <h3>{index + 1}. {career['career']}</h3>
                    <h4>Match Score</h4>
                    <h2>{score:.2f}%</h2>
                    <p>{career['description']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.progress(
                    min(max(score / 100, 0.0), 1.0)
                )

        # ----------------------------------
        # CAREER MATCHING CHART
        # ----------------------------------

        st.divider()

        st.subheader("📊 Career Matching Comparison")

        chart_data = pd.DataFrame({
            "Career": [
                career["career"]
                for career in recommendations
            ],
            "Match Score": [
                float(career["match_score"])
                for career in recommendations
            ]
        })

        st.bar_chart(
            chart_data,
            x="Career",
            y="Match Score"
        )

        # ----------------------------------
        # BEST CAREER
        # ----------------------------------

        st.divider()

        st.subheader("⭐ Your Best Career Match")

        st.markdown(
            f"""
            <div class="best-card">
            <h2>{best_career['career']}</h2>
            <p>{best_career['description']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ----------------------------------
        # SKILL GAP ANALYSIS
        # ----------------------------------

        st.divider()

        st.subheader("🧠 Skill Gap Analysis")

        try:

            skill_result = analyze_skill_gap(
                student_skills,
                best_career
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### ✅ Available Skills")

                available = skill_result.get(
                    "available_skills", []
                )

                if available:
                    for skill in available:
                        st.write(f"✔️ {skill}")
                else:
                    st.write("No matching skills found.")

            with col2:

                st.markdown("### 📌 Skills to Improve")

                missing = skill_result.get(
                    "missing_skills", []
                )

                if missing:
                    for skill in missing:
                        st.write(f"📌 {skill}")
                else:
                    st.success("You have all listed required skills!")

        except Exception as e:
            st.warning(f"Skill gap analysis could not be completed: {e}")

        # ----------------------------------
        # CAREER ROADMAP
        # ----------------------------------

        st.divider()

        st.subheader("🗺️ Your Career Roadmap")

        try:

            roadmap = get_career_roadmap(
                best_career["career"]
            )

            if roadmap:
                for index, step in enumerate(roadmap):
                    st.checkbox(
                        str(step),
                        key=f"roadmap_{index}_{best_career['career']}"
                    )
            else:
                st.info("No roadmap steps available.")

        except Exception as e:
            st.warning(f"Career roadmap could not be loaded: {e}")

        # ----------------------------------
        # DOWNLOAD REPORT
        # ----------------------------------

        st.divider()

        st.subheader("📥 Download Your Career Report")

        report_data = []

        for career in recommendations:

            report_data.append({
                "Student Name": st.session_state["student_name"],
                "Education": st.session_state["education"],
                "Career": career["career"],
                "Match Score": career["match_score"],
                "Description": career["description"]
            })

        report_df = pd.DataFrame(report_data)

        csv_data = report_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Career Report",
            data=csv_data,
            file_name="career_recommendation_report.csv",
            mime="text/csv"
        )


# ----------------------------------
# ABOUT PROJECT PAGE
# ----------------------------------

elif page == "About Project":

    st.title("📘 About Project")

    st.subheader("AI Career Recommendation System")

    st.write("""
    The AI Career Recommendation System is designed to help
    students identify suitable career paths based on their
    skills and interests.

    The system analyzes student information and provides
    career recommendations, matching scores, skill gap
    analysis and a career learning roadmap.
    """)

    st.subheader("🛠️ Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Machine Learning / NLP techniques"
    ]

    for technology in technologies:
        st.write(f"✔️ {technology}")

    st.subheader("📂 Main Modules")

    modules = [
        "Career Recommendation Engine",
        "Skill Gap Analyzer",
        "Career Roadmap",
        "Interactive Dashboard"
    ]

    for module in modules:
        st.write(f"• {module}")


# ----------------------------------
# ABOUT ME PAGE
# ----------------------------------

elif page == "About Me":

    st.title("👩‍🎓 About Me")

    st.subheader("Akriti")

    st.write("B.Tech CSE (AI/ML) Student")

    st.write("""
    I am a Computer Science student interested in
    Artificial Intelligence, Machine Learning and
    Python development.

    This project is developed to help students explore
    suitable career paths using their skills and interests.
    """)

    st.info("Thank you for visiting my project! ❤️")