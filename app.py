
import streamlit as st

from question_generator import generate_questions
from answer_evaluator import evaluate_answer
from pdf_report import generate_pdf_report


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Mock Interview Platform",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM CSS ----------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.3rem;
        font-weight: 750;
        color: #2563EB;
        margin-bottom: 5px;
    }

    .subtitle {
        font-size: 1.05rem;
        color: #64748b;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 1.5rem;
        font-weight: 650;
        margin-top: 10px;
        margin-bottom: 15px;
    }

    .info-text {
        color: #64748b;
        font-size: 0.9rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ---------------- SESSION STATE ----------------

if "questions" not in st.session_state:
    st.session_state.questions = []

if "evaluations" not in st.session_state:
    st.session_state.evaluations = {}


# ---------------- RESET INTERVIEW ----------------

def reset_interview():
    st.session_state.questions = []
    st.session_state.evaluations = {}

    for key in list(st.session_state.keys()):
        if key.startswith("answer_"):
            del st.session_state[key]


# ---------------- APPLICATION HEADER ----------------

st.markdown(
    '<div class="main-title">🎯 AI-Powered Smart Mock Interview</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
    Practice interviews with AI-generated questions, answer evaluation,
    performance scoring, and personalized feedback.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR CONFIGURATION ----------------

with st.sidebar:

    st.header("⚙️ Interview Settings")

    st.write("Configure your interview below.")

    domains = [
        "AI/ML",
        "DevOps",
        "Web Development",
        "Banking",
        "HR",
        "Software Engineering"
    ]

    domain = st.selectbox(
        "Interview Domain",
        domains
    )

    role = st.text_input(
        "Job Role",
        placeholder="Example: Python Developer"
    )

    experience = st.selectbox(
        "Experience Level",
        ["Fresher", "0-2 Years", "2-5 Years", "5+ Years"]
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Easy", "Medium", "Hard"]
    )

    number_of_questions = st.slider(
        "Number of Questions",
        min_value=1,
        max_value=10,
        value=5
    )

    st.divider()

    generate_button = st.button(
        "🚀 Generate Interview",
        type="primary",
        use_container_width=True
    )

    if st.button(
        "🔄 Reset Interview",
        use_container_width=True
    ):
        reset_interview()
        st.rerun()

    st.divider()

    st.caption("AI Mock Interview Platform")
    st.caption("Powered by Groq API and Streamlit")


# ---------------- GENERATE QUESTIONS ----------------

if generate_button:

    if not role.strip():

        st.warning("Please enter a job role in the sidebar.")

    else:

        with st.spinner("🤖 AI is preparing your interview questions..."):

            try:

                response = generate_questions(
                    domain,
                    role,
                    experience,
                    difficulty,
                    number_of_questions
                )

                questions = [
                    line.strip()
                    for line in response.splitlines()
                    if line.strip()
                ]

                if not questions:

                    st.error(
                        "No questions were generated. Please try again."
                    )

                else:

                    st.session_state.questions = questions
                    st.session_state.evaluations = {}

                    for key in list(st.session_state.keys()):
                        if key.startswith("answer_"):
                            del st.session_state[key]

                    st.success(
                        "Your interview questions are ready!"
                    )

            except Exception as error:

                st.error(
                    f"Error generating interview questions: {error}"
                )


# ---------------- INTERVIEW DASHBOARD ----------------

if st.session_state.questions:

    st.markdown(
        '<div class="section-title">📝 Your Interview Questions</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Total questions: {len(st.session_state.questions)} | "
        f"Evaluated: {len(st.session_state.evaluations)}"
    )

    for index, question in enumerate(st.session_state.questions):

        with st.container(border=True):

            st.markdown(f"### Question {index + 1}")

            st.write(question)

            answer = st.text_area(
                "Your Answer",
                key=f"answer_{index}",
                height=140,
                placeholder="Type your interview answer here..."
            )

            if st.button(
                f"Evaluate Answer {index + 1}",
                key=f"evaluate_{index}",
                type="primary"
            ):

                if not answer.strip():

                    st.warning(
                        "Please enter your answer before evaluation."
                    )

                else:

                    with st.spinner("Evaluating your answer..."):

                        try:

                            evaluation = evaluate_answer(
                                question,
                                answer,
                                domain,
                                role
                            )

                            score = float(evaluation["score"])

                            if not 0 <= score <= 10:
                                raise ValueError(
                                    "Score must be between 0 and 10."
                                )

                            st.session_state.evaluations[index] = evaluation

                        except Exception as error:

                            st.error(
                                f"Evaluation error: {error}"
                            )

            # Display evaluation

            if index in st.session_state.evaluations:

                evaluation = st.session_state.evaluations[index]

                st.divider()

                st.markdown("#### 📊 Evaluation Result")

                st.metric(
                    "AI Evaluation Score",
                    f"{evaluation['score']}/10"
                )

                st.markdown("**✅ Strengths**")

                for point in evaluation["strengths"]:
                    st.write(f"• {point}")

                st.markdown("**📌 Areas for Improvement**")

                for point in evaluation["improvements"]:
                    st.write(f"• {point}")

                st.markdown("**💡 Personalized Feedback**")

                st.write(evaluation["feedback"])

                with st.expander("View Suggested Answer"):

                    st.write(evaluation["suggested_answer"])


# ---------------- OVERALL PERFORMANCE REPORT ----------------

if st.session_state.evaluations:

    st.divider()

    st.markdown(
        '<div class="section-title">📊 Overall Performance</div>',
        unsafe_allow_html=True
    )

    evaluations = list(st.session_state.evaluations.values())

    total_attempted = len(evaluations)

    total_marks = sum(
        float(item["score"]) for item in evaluations
    )

    total_possible_marks = total_attempted * 10

    average_score = total_marks / total_attempted

    percentage = (
        total_marks / total_possible_marks
    ) * 100

    if average_score >= 8:
        performance = "Excellent"

    elif average_score >= 6:
        performance = "Good"

    elif average_score >= 4:
        performance = "Average"

    else:
        performance = "Needs Improvement"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Questions Attempted",
            f"{total_attempted}/{len(st.session_state.questions)}"
        )

    with col2:
        st.metric(
            "Total Marks",
            f"{total_marks:.1f}/{total_possible_marks}"
        )

    with col3:
        st.metric(
            "Average Score",
            f"{average_score:.2f}/10"
        )

    with col4:
        st.metric(
            "Percentage",
            f"{percentage:.1f}%"
        )

    st.markdown("#### Performance Summary")

    st.progress(min(percentage / 100, 1.0))

    st.success(f"Overall Performance: {performance}")

    st.caption(
        "This report is based on questions evaluated so far. "
        "Scores are AI-generated practice feedback."
    )

    # ---------------- PDF REPORT ----------------

    st.divider()

    st.markdown("#### 📄 Download Interview Report")

    try:

        pdf_data = generate_pdf_report(
            domain=domain,
            role=role,
            experience=experience,
            difficulty=difficulty,
            evaluations=st.session_state.evaluations,
            total_questions=len(st.session_state.questions),
            questions=st.session_state.questions
        )

        st.download_button(
            label="⬇️ Download PDF Report",
            data=pdf_data,
            file_name="Interview_Performance_Report.pdf",
            mime="application/pdf",
            type="primary"
        )

    except Exception as error:

        st.error(
            f"Unable to generate PDF report: {error}"
        )


# ---------------- EMPTY STATE ----------------

if not st.session_state.questions:

    st.info(
        "👈 Configure your interview settings in the sidebar "
        "and click **Generate Interview** to begin."
    )
