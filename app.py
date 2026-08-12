import streamlit as st
import pandas as pd

from agent import predict_complaint


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Smart Emergency Complaint Prioritizer",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE - DASHBOARD
# ============================================================

if "total_complaints" not in st.session_state:
    st.session_state.total_complaints = 0

if "high_count" not in st.session_state:
    st.session_state.high_count = 0

if "medium_count" not in st.session_state:
    st.session_state.medium_count = 0

if "low_count" not in st.session_state:
    st.session_state.low_count = 0


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #f8fafc 0%,
        #eef2ff 100%
    );
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

/* Main Title */

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #64748b;
    margin-bottom: 35px;
}

/* Information Cards */

.info-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 15px rgba(15, 23, 42, 0.06);
    text-align: center;
}

.info-number {
    font-size: 28px;
    font-weight: 700;
    color: #1d4ed8;
}

.info-text {
    font-size: 14px;
    color: #64748b;
}

/* Section Titles */

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #1e293b;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    margin-top: 45px;
    padding-top: 20px;
    border-top: 1px solid #cbd5e1;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🚨 About")

    st.write(
        "Smart Emergency Complaint Prioritizer uses "
        "Machine Learning and Natural Language Processing "
        "to classify complaints according to their urgency."
    )

    st.markdown("---")

    st.markdown("### 🤖 Machine Learning")

    st.write("**Algorithm:** Support Vector Machine")

    st.write("**Feature Extraction:** TF-IDF")

    st.write("**Department Encoding:** One-Hot Encoding")

    st.markdown("---")

    st.markdown("### 📊 Priority Levels")

    st.write("🔴 **High** — Immediate attention")

    st.write("🟠 **Medium** — Needs timely attention")

    st.write("🟢 **Low** — Normal priority")


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">'
    '🚨 Smart Emergency Complaint Prioritizer'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered complaint classification for faster response prioritization'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# DASHBOARD
# ============================================================

st.markdown(
    '<div class="section-title">'
    '📊 Complaint Dashboard'
    '</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "📋 Total Complaints",
        st.session_state.total_complaints
    )

with col2:

    st.metric(
        "🔴 High Priority",
        st.session_state.high_count
    )

with col3:

    st.metric(
        "🟠 Medium Priority",
        st.session_state.medium_count
    )

with col4:

    st.metric(
        "🟢 Low Priority",
        st.session_state.low_count
    )


# ============================================================
# MODEL INFORMATION
# ============================================================

st.markdown("")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="info-card">
        <div class="info-number">🤖 SVM</div>
        <div class="info-text">
            Machine Learning Model
        </div>
    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="info-card">
        <div class="info-number">📝 NLP</div>
        <div class="info-text">
            Complaint Text Analysis
        </div>
    </div>
    """, unsafe_allow_html=True)


with col3:

    st.markdown("""
    <div class="info-card">
        <div class="info-number">⚡ 3 Levels</div>
        <div class="info-text">
            High • Medium • Low
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# COMPLAINT INPUT
# ============================================================

st.markdown(
    '<div class="section-title">'
    '📝 Submit a Complaint'
    '</div>',
    unsafe_allow_html=True
)

complaint = st.text_area(
    "Complaint Description",
    placeholder=(
        "Example: There is a dangerous open manhole "
        "on the main road and people are at risk..."
    ),
    height=150,
    label_visibility="collapsed"
)


# ============================================================
# DEPARTMENT
# ============================================================

st.markdown(
    '<div class="section-title">'
    '🏢 Select Department'
    '</div>',
    unsafe_allow_html=True
)

department = st.selectbox(
    "Department",
    [
        "Water Supply",
        "Electricity",
        "Sanitation",
        "Public Works",
        "Health",
        "Transport",
        "Other"
    ],
    label_visibility="collapsed"
)


# ============================================================
# PREDICT BUTTON
# ============================================================

st.markdown("")

predict_button = st.button(
    "🚨 Predict Complaint Priority",
    use_container_width=True
)


# ============================================================
# PREDICTION RESULT
# ============================================================

if predict_button:

    if not complaint.strip():

        st.warning(
            "⚠️ Please enter a complaint before predicting."
        )

    else:

        with st.spinner("Analyzing complaint..."):

            prediction = predict_complaint(
                complaint,
                department
            )

        prediction = str(
            prediction
        ).lower().strip()


        # Update dashboard

        st.session_state.total_complaints += 1


        if prediction == "high":

            st.session_state.high_count += 1

        elif prediction == "medium":

            st.session_state.medium_count += 1

        else:

            st.session_state.low_count += 1


        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">'
            '📊 Prediction Result'
            '</div>',
            unsafe_allow_html=True
        )


        if prediction == "high":

            st.error(
                "🔴 HIGH PRIORITY"
            )

            st.write(
                "⚠️ This complaint requires immediate attention."
            )

            st.info(
                "Recommended Action: Forward the complaint "
                "for immediate review."
            )


        elif prediction == "medium":

            st.warning(
                "🟠 MEDIUM PRIORITY"
            )

            st.write(
                "⏳ This complaint requires timely attention."
            )

            st.info(
                "Recommended Action: Review and resolve "
                "within a reasonable timeframe."
            )


        else:

            st.success(
                "🟢 LOW PRIORITY"
            )

            st.write(
                "✅ This complaint can follow the normal "
                "complaint handling process."
            )

            st.info(
                "Recommended Action: Process through "
                "the standard workflow."
            )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">

Smart Emergency Complaint Prioritizer
<br>
Machine Learning • NLP • SVM • Streamlit

</div>
""", unsafe_allow_html=True)