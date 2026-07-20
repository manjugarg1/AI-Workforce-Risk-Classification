import streamlit as st
import pickle
import pandas as pd

# Load Trained Model
with open("models/best_model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="AI Workforce Risk Classification",
    page_icon="🤖",
    layout="wide"
)

st.sidebar.title("📊 Project Details")

st.sidebar.success("Machine Learning Classification Project")

st.sidebar.markdown("""
### 📚 Model Information

**Algorithm Used**

✔ Logistic Regression

---

### 🎯 Accuracy

**90.5%**

---

### 👩‍💻 Developer

Manju Garg

B.Tech CSE (AI & ML)

---

### 🛠 Technologies

- Python
- Streamlit
- Scikit-Learn
- Pandas
- NumPy
""")

st.markdown("""
<h1 style='text-align:center;
color:#1E88E5;
font-size:42px;'>
🤖 AI Workforce Displacement Risk Classification
</h1>

<h4 style='text-align:center;
color:gray;'>
Predict Workforce Displacement Risk using Machine Learning
</h4>
""", unsafe_allow_html=True)

st.info("""
### 📌 About this Project

This Machine Learning application predicts the **Workforce Displacement Risk Level**
using AI adoption, automation risk, economic indicators and workforce statistics.

The prediction classifies a workforce into:

🟢 **Low Risk**

🟡 **Medium Risk**

🔴 **High Risk**
""")

st.sidebar.title("📌 About")

st.sidebar.info("""
This application predicts AI Workforce
Displacement Risk using a Machine Learning model.

Developed using:

• Python
• Scikit-learn
• Streamlit
• Pandas
""")

st.markdown("---")
st.header("📋 Enter Workforce Information")

col1, col2 = st.columns(2)

with col1:

    country = st.selectbox(
        "Country",
        [
            "United States",
            "China",
            "India",
            "Germany",
            "Japan"
        ]
    )

    region = st.selectbox(
        "Region",
        [
            "North America",
            "East Asia",
            "South Asia",
            "Europe"
        ]
    )

    income_group = st.selectbox(
        "Income Group",
        [
            "High Income",
            "Upper Middle Income",
            "Lower Middle Income",
            "Low Income"
        ]
    )

    year = st.selectbox(
        "Year",
        [2020,2021,2022,2023,2024,2025,2026]
    )

with col2:

    quarter = st.selectbox(
        "Quarter",
        [1,2,3,4]
    )

    industry_sector = st.selectbox(
        "Industry",
        [
            "Technology & Software",
            "Finance & Banking",
            "Healthcare & Life Sciences",
            "Manufacturing & Industry",
            "Retail & E-Commerce"
        ]
    )

    automation_risk = st.slider(
        "Automation Risk Score",
        0.0,
        1.0,
        0.50
    )

    ai_adoption = st.slider(
        "AI Adoption Index",
        0.0,
        1.0,
        0.50
    )

    gdp_per_capita = st.number_input(
    "GDP Per Capita (USD)",
    min_value=0,
    value=25000
    )

    ai_cited_layoffs = st.number_input(
        "AI Cited Layoff Announcements",
        min_value=0,
        value=10
    )

    ai_skill_wage_premium = st.number_input(
        "AI Skill Wage Premium (%)",
        min_value=0.0,
        value=10.0
    )

    pct_workforce_female = st.slider(
        "Female Workforce (%)",
        0.0,
        100.0,
        40.0
    )

    pct_displaced_roles_female = st.slider(
        "Female Displaced Roles (%)",
        0.0,
        100.0,
        30.0
    )

    reskilling_programs = st.number_input(
        "Reskilling Programs Count",
        min_value=0,
        value=20
    )

    govt_ai_policy = st.slider(
        "Government AI Policy Score",
        1.0,
        10.0,
        5.0
    )

    ai_tool_adoption = st.slider(
        "AI Tool Adoption (%)",
        0.0,
        100.0,
        50.0
    )

st.markdown("---")

predict = st.button(
    "🔍 Predict Workforce Risk",
    use_container_width=True
)

if predict:

    quarter_label = f"{year}-Q{quarter}"

    input_data = pd.DataFrame({

        "country":[country],
        "region":[region],
        "income_group":[income_group],
        "year":[year],
        "quarter":[quarter],
        "quarter_label":[quarter_label],
        "industry_sector":[industry_sector],
        "sector_automation_risk_score":[automation_risk],
        "gdp_per_capita_usd":[gdp_per_capita],
        "ai_adoption_index":[ai_adoption],
        "ai_cited_layoff_announcements":[ai_cited_layoffs],
        "ai_skill_wage_premium_pct":[ai_skill_wage_premium],
        "pct_workforce_female":[pct_workforce_female],
        "pct_displaced_roles_female":[pct_displaced_roles_female],
        "reskilling_programs_count":[reskilling_programs],
        "govt_ai_policy_score_1_to_10":[govt_ai_policy],
        "ai_tool_adoption_pct":[ai_tool_adoption]

    })

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    confidence = probability.max() * 100

    st.markdown("---")

    st.subheader("🎯 Prediction Result")

    if prediction[0] == "Low":

        st.success("""
    ## 🟢 LOW RISK

    The workforce has a **low probability**
    of AI-based displacement.
    """)

    elif prediction[0] == "Medium":

        st.warning("""
    ## 🟡 MEDIUM RISK

    The workforce has a **moderate probability**
    of AI-based displacement.
    """)

    else:

        st.error("""
    ## 🔴 HIGH RISK

    The workforce has a **high probability**
    of AI-based displacement.
    """)

    st.metric("Prediction Confidence", f"{confidence:.2f}%")

    st.markdown("---")

    st.subheader("📄 Input Summary")

    st.dataframe(input_data, use_container_width=True)

    probabilities = model.predict_proba(input_data)[0]

    st.subheader("📊 Prediction Probabilities")

    prob_df = pd.DataFrame({
        "Risk Level": model.classes_,
        "Probability (%)": probabilities * 100
    })

    st.bar_chart(prob_df.set_index("Risk Level"))

st.markdown("---")

st.caption(
"""
Developed by **Manju Garg**

B.Tech Computer Science & Engineering (AI & ML)

Machine Learning Project | 2026
"""
)