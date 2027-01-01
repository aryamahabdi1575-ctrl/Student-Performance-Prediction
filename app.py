
import streamlit as st
import pandas as pd
import joblib

# PAGE CONFIGURATION
st.set_page_config(
    page_title="EDU.AI | Student Intelligence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD DATASET
@st.cache_data
def load_data():
    return pd.read_csv("student-mat.csv", sep=";")

try:
    df = load_data()
    data_loaded = True
except FileNotFoundError:
    df = pd.DataFrame()
    data_loaded = False


# LOAD TRAINED MODEL
@st.cache_resource
def load_model():
    return joblib.load("student_performance_model.pkl")


# LOAD MODEL METRICS
@st.cache_data
def load_metrics():
    return joblib.load("model_metrics.pkl")


# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090912, #11152b, #211333);
    color: white;
}
header[data-testid="stHeader"] {
    background: transparent;
}
h1, h2, h3 {
    color: white !important;
}
p {
    color: #c8bfd8;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101020, #171326);
    border-right: 1px solid #302443;
}
[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}
[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.04);
    padding: 12px;
    border-radius: 11px;
}
[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(134,57,110,0.25);
    border-color: #86396e;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #211a32, #302044);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #49316a;
}
[data-testid="stMetricValue"] {
    color: white;
}
.custom-card {
    background: linear-gradient(135deg, #1b1930, #29203c);
    border: 1px solid #49316a;
    padding: 23px;
    border-radius: 16px;
    min-height: 150px;
    margin-bottom: 15px;
}
.custom-card h3 {
    color: #d8b9ff !important;
    font-size: 19px;
}
.custom-card p {
    color: #c8bfd8;
    font-size: 14px;
    line-height: 1.6;
}
hr {
    border-color: #393047;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:

    st.html("""
    <div style="padding: 12px 4px 22px 4px;">
        <div style="
            background: linear-gradient(135deg, #52366F, #86396E);
            padding: 13px;
            border-radius: 14px;
            width: 48px;
            text-align: center;
            font-size: 25px;">
            🎓
        </div>
        <h2 style="margin: 12px 0 2px 0; color: white;">
            EDU.AI
        </h2>
        <p style="
            color: #A99ABF;
            font-size: 10px;
            letter-spacing: 2px;
            margin: 0;">
            STUDENT INTELLIGENCE
        </p>
    </div>
    <hr style="border-color: #393047;">
    <p style="
        color:#A99ABF;
        font-size:11px;
        letter-spacing:1px;">
        WORKSPACE
    </p>
    """)

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📊 Student Analytics",
            "🤖 AI Predictions",
            "📈 Model Evaluation",
            "🎓 Smart Education",
            "ℹ️ About Project"
        ],
        label_visibility="collapsed"
    )

    st.html("""
    <div style="
        background:#211A32;
        padding:15px;
        border-radius:12px;
        margin-top:35px;">
        <p style="color:#D8B9FF; margin:0; font-weight:bold;">
            ✨ AI Powered Platform
        </p>
        <p style="
            color:#A99ABF;
            font-size:11px;
            margin:5px 0 0 0;">
            Smart insights. Better decisions.
        </p>
    </div>
    """)


# MAIN HEADER
st.markdown("""
<h1 style="font-size:34px;">
    🎓 AI Student Analytics Platform
</h1>
<p style="color:#A99ABF; font-size:15px;">
    Machine Learning Based Student Performance Analysis
</p>
""", unsafe_allow_html=True)

st.markdown("---")


# DASHBOARD
if page == "🏠 Dashboard":

    st.subheader("Dashboard Overview")

    st.write(
        "Welcome to EDU.AI — your intelligent student "
        "performance analytics platform."
    )

    if data_loaded:
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Students", len(df))
        col2.metric("Average Final Grade", f"{df['G3'].mean():.2f}/20")
        col3.metric("Dataset Features", len(df.columns))
    else:
        st.error("Student dataset not found.")

    st.markdown("---")
    st.subheader("Platform Features")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="custom-card">
            <h3>📊 Student Analytics</h3>
            <p>Explore student records, academic patterns
            and performance indicators.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="custom-card">
            <h3>🤖 AI Predictions</h3>
            <p>Use Machine Learning to estimate student
            academic performance.</p>
        </div>
        """, unsafe_allow_html=True)

    c3, c4 = st.columns(2)

    with c3:
        st.markdown("""
        <div class="custom-card">
            <h3>📈 Model Evaluation</h3>
            <p>Understand model performance through
            evaluation metrics.</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="custom-card">
            <h3>🎓 Smart Education</h3>
            <p>Discover useful insights from student
            academic information.</p>
        </div>
        """, unsafe_allow_html=True)


# STUDENT ANALYTICS
elif page == "📊 Student Analytics":

    st.subheader("📊 Student Analytics")
    st.write("Explore the real student performance dataset.")

    if data_loaded:

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Students", len(df))
        col2.metric("Average Final Grade", f"{df['G3'].mean():.2f}/20")
        col3.metric("Highest Final Grade", f"{df['G3'].max()}/20")

        st.markdown("---")

        st.subheader("📈 Final Grade Distribution")

        grade_counts = (
            df["G3"]
            .value_counts()
            .sort_index()
        )

        st.bar_chart(
            grade_counts,
            x_label="Final Grade (G3)",
            y_label="Number of Students"
        )

        st.markdown("---")

        st.subheader("👥 Gender-wise Performance")

        gender_performance = (
            df.groupby("sex")["G3"]
            .mean()
            .rename(index={"F": "Female", "M": "Male"})
            .reset_index()
        )

        gender_performance.columns = [
            "Gender",
            "Average Final Grade"
        ]

        st.bar_chart(
            gender_performance,
            x="Gender",
            y="Average Final Grade"
        )

        st.markdown("---")

        st.subheader("📋 Student Records")

        st.caption("Showing student academic information from the dataset.")

        st.dataframe(
            df[["school", "sex", "age", "studytime",
                "absences", "G1", "G2", "G3"]],
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "G1 = First period grade | "
            "G2 = Second period grade | "
            "G3 = Final grade"
        )

    else:
        st.error(
            "Dataset not found. Please keep student-mat.csv "
            "in the project folder."
        )


# AI PREDICTIONS
elif page == "🤖 AI Predictions":

    st.subheader("🤖 Student Performance Prediction")

    st.write(
        "Enter student academic details to estimate "
        "the final grade using the trained ML model."
    )

    try:
        model = load_model()

        with st.form("prediction_form"):

            st.markdown("### 👨‍🎓 Student Information")

            col1, col2 = st.columns(2)

            with col1:
                school = st.selectbox(
                    "School",
                    ["GP", "MS"]
                )

                sex = st.selectbox(
                    "Gender",
                    ["F", "M"]
                )

                age = st.number_input(
                    "Age",
                    min_value=15,
                    max_value=22,
                    value=17
                )

                studytime = st.selectbox(
                    "Weekly Study Time",
                    [1, 2, 3, 4],
                    format_func=lambda x: {
                        1: "Less than 2 hours",
                        2: "2 to 5 hours",
                        3: "5 to 10 hours",
                        4: "More than 10 hours"
                    }[x]
                )

            with col2:
                failures = st.number_input(
                    "Past Class Failures",
                    min_value=0,
                    max_value=4,
                    value=0
                )

                absences = st.number_input(
                    "Number of Absences",
                    min_value=0,
                    max_value=100,
                    value=0
                )

                g1 = st.number_input(
                    "First Period Grade (G1)",
                    min_value=0,
                    max_value=20,
                    value=10
                )

                g2 = st.number_input(
                    "Second Period Grade (G2)",
                    min_value=0,
                    max_value=20,
                    value=10
                )

            submitted = st.form_submit_button(
                "🚀 Predict Final Grade",
                use_container_width=True
            )

        if submitted:

            input_data = pd.DataFrame([{
                "school": school,
                "sex": sex,
                "age": age,
                "studytime": studytime,
                "failures": failures,
                "absences": absences,
                "G1": g1,
                "G2": g2
            }])

            prediction = model.predict(input_data)[0]

            st.markdown("---")
            st.subheader("✨ Prediction Result")

            st.metric(
                "Predicted Final Grade (G3)",
                f"{prediction:.2f} / 20"
            )

            if prediction >= 15:
                st.success("The model estimates a strong final grade.")
            elif prediction >= 10:
                st.info("The model estimates a moderate final grade.")
            else:
                st.warning(
                    "The model estimates a lower final grade. "
                    "Academic support may be helpful."
                )

            st.caption(
                "This is an estimated grade from a machine learning "
                "model, not a guaranteed result."
            )

    except FileNotFoundError:
        st.error(
            "Trained model file not found. "
            "Please run train_model.py first."
        )
    except Exception as e:
        st.error(f"Prediction error: {e}")


# MODEL EVALUATION
elif page == "📈 Model Evaluation":

    st.subheader("📈 Model Evaluation")

    try:
        metrics = load_metrics()

        st.write(
            "The following metrics show how the trained "
            "model performed on the test dataset."
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "MAE",
            f"{metrics['MAE']:.2f}"
        )

        col2.metric(
            "RMSE",
            f"{metrics['RMSE']:.2f}"
        )

        col3.metric(
            "R² Score",
            f"{metrics['R2']:.2f}"
        )

        st.markdown("---")

        st.subheader("📘 Understanding the Metrics")

        st.write("""
        **1. Mean Absolute Error (MAE)**

        Shows the average absolute difference between
        predicted grades and actual grades.
        Lower values are better.

        **2. Root Mean Squared Error (RMSE)**

        Measures prediction errors while giving larger
        errors more influence.
        Lower values are better.

        **3. R² Score**

        Indicates how much of the variation in final grades
        is explained by the model on the test dataset.
        A value closer to 1 generally indicates a better fit.
        """)

        st.info(
            "R² is not the same as prediction accuracy. "
            "These metrics describe performance on the test dataset."
        )

    except FileNotFoundError:
        st.error(
            "Model metrics file not found. "
            "Please run train_model.py first."
        )
    except Exception as e:
        st.error(f"Evaluation error: {e}")


# SMART EDUCATION
elif page == "🎓 Smart Education":

    st.subheader("🎓 Smart Education")
    st.write(
        "Explore academic insights and learning recommendations "
        "based on student performance data."
    )

    if data_loaded:

        st.markdown("---")
        st.subheader("📚 Study Time Insights")

        study_insights = (
            df.groupby("studytime")["G3"]
            .mean()
            .reset_index()
        )

        study_insights.columns = [
            "Weekly Study Time",
            "Average Final Grade"
        ]

        st.bar_chart(
            study_insights,
            x="Weekly Study Time",
            y="Average Final Grade"
        )

        st.markdown("---")
        st.subheader("📊 Academic Performance")

        average_grade = df["G3"].mean()
        passed_students = len(df[df["G3"] >= 10])
        total_students = len(df)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Grade",
            f"{average_grade:.2f}/20"
        )

        col2.metric(
            "Students with Grade 10+",
            passed_students
        )

        col3.metric(
            "Total Students",
            total_students
        )

        st.markdown("---")
        st.subheader("💡 Learning Recommendations")

        st.info(
            "📖 Build a consistent study routine and "
            "revise lessons regularly."
        )

        st.info(
            "📝 Practice exercises and review previous "
            "academic topics."
        )

        st.info(
            "🎯 Monitor academic progress through G1, G2 "
            "and final grade trends."
        )

        st.caption(
            "These are general learning suggestions based "
            "on dataset insights, not individual diagnoses."
        )

    else:
        st.error("Student dataset not found.")  
# ABOUT PROJECT
elif page == "ℹ️ About Project":

    st.subheader("About EDU.AI")

    st.write("""
    EDU.AI is a Machine Learning based student analytics
    platform designed to explore academic data and
    predict student performance.

    **Technologies Used**

    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Matplotlib
    - Seaborn
    - Streamlit
    - Joblib

    **Dataset**

    UCI Student Performance Dataset.

    **Prediction Target**

    G3 - Final Student Grade.

    **Project Goal**

    To use data analysis and Machine Learning to understand
    student academic performance.
    """)


# FOOTER
st.markdown("---")

st.markdown("""
<p style="
    text-align:center;
    color:#88799f;
    font-size:12px;">
    EDU.AI | Student Intelligence Platform
    <br>
    Built with Python & Machine Learning
</p>
""", unsafe_allow_html=True)

