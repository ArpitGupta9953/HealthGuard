import os
import pickle
import streamlit as st

# ── PAGE CONFIG ──
st.set_page_config(
    page_title='HealthGuard AI',
    layout='wide',
    page_icon='🛡️',
    initial_sidebar_state='expanded'
)

# ── CUSTOM CSS - Completely unique green/teal theme ──
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e, #16213e, #0f3460);
        border-right: 2px solid #00d4aa;
    }
    
    /* Sidebar text */
    [data-testid="stSidebar"] * {
        color: #e0e0e0 !important;
    }

    /* Main title */
    .main-title {
        background: linear-gradient(90deg, #00d4aa, #00b4d8, #0077b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        margin-bottom: 0;
    }

    .sub-title {
        color: #a0c4ff;
        text-align: center;
        font-size: 1.1rem;
        margin-top: 0;
        margin-bottom: 1.5rem;
    }

    /* Cards */
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f, #0d2137);
        border: 1px solid #00d4aa;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        margin: 10px 0;
    }

    /* Section headers */
    .section-header {
        color: #00d4aa;
        font-size: 1.4rem;
        font-weight: 700;
        border-left: 4px solid #00d4aa;
        padding-left: 12px;
        margin: 20px 0 10px 0;
    }

    /* Result box */
    .result-positive {
        background: linear-gradient(135deg, #4a0000, #7a0000);
        border: 2px solid #ff4444;
        border-radius: 12px;
        padding: 15px;
        color: #ffaaaa;
        font-size: 1.1rem;
        font-weight: 600;
    }
    .result-negative {
        background: linear-gradient(135deg, #004a00, #007a00);
        border: 2px solid #44ff44;
        border-radius: 12px;
        padding: 15px;
        color: #aaffaa;
        font-size: 1.1rem;
        font-weight: 600;
    }

    /* Risk badge */
    .risk-high {
        background: #7a0000;
        color: #ffaaaa;
        padding: 8px 18px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 1rem;
        display: inline-block;
    }
    .risk-medium {
        background: #7a5200;
        color: #ffd580;
        padding: 8px 18px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 1rem;
        display: inline-block;
    }
    .risk-low {
        background: #004a00;
        color: #aaffaa;
        padding: 8px 18px;
        border-radius: 20px;
        font-weight: 700;
        font-size: 1rem;
        display: inline-block;
    }

    /* Recommendation card */
    .rec-card {
        background: rgba(0, 212, 170, 0.08);
        border-left: 3px solid #00d4aa;
        border-radius: 8px;
        padding: 10px 15px;
        margin: 6px 0;
        color: #d0f0ea;
    }

    /* Input labels */
    label {
        color: #a0c4ff !important;
        font-weight: 500 !important;
    }

    /* Buttons */
    .stButton > button, .stFormSubmitButton > button {
        background: linear-gradient(90deg, #00d4aa, #0077b6) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 30px !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        width: 100% !important;
        transition: 0.3s !important;
    }

    /* Radio buttons */
    .stRadio label { color: #a0c4ff !important; }

    /* Number input */
    input[type="number"] {
        background: #1e3a5f !important;
        color: #ffffff !important;
        border: 1px solid #00d4aa !important;
        border-radius: 8px !important;
    }

    /* Divider */
    hr { border-color: #00d4aa44; }

    /* Tab styling */
    .stTabs [data-baseweb="tab"] {
        background: #1e3a5f;
        color: #a0c4ff;
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #00d4aa, #0077b6) !important;
        color: white !important;
    }

    /* BMI Gauge text */
    .bmi-result {
        font-size: 1.5rem;
        font-weight: 800;
        color: #00d4aa;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ── LOAD MODELS ──
BASE = os.path.join(os.getcwd(), "saved-models")
diabetes_model   = pickle.load(open(os.path.join(BASE, "diabetes_model.sav"),  'rb'))
parkinsons_model = pickle.load(open(os.path.join(BASE, "parkinsons_model.sav"), 'rb'))
hearts_model     = pickle.load(open(os.path.join(BASE, "hearts_model.sav"),    'rb'))

# ── RISK LOGIC ──
def classify_risk(prob):
    if prob > 0.70:   return "🔴 High Risk",   "high"
    elif prob > 0.40: return "🟡 Medium Risk",  "medium"
    else:             return "🟢 Low Risk",     "low"

RECOMMENDATIONS = {
    "High": [
        "🏥 Consult a doctor or specialist immediately — do not delay.",
        "💊 Follow prescribed medication and treatment plans strictly.",
        "🚭 Quit smoking and avoid alcohol completely.",
        "🥗 Adopt a strict low-sugar, low-fat, low-sodium diet.",
        "🏃 Engage in light physical activity only as approved by your doctor.",
        "📅 Schedule health check-ups every 1–3 months.",
        "😴 Ensure 7–8 hours of quality sleep every night.",
        "🧘 Manage stress through yoga or meditation daily.",
    ],
    "Medium": [
        "🩺 Book a doctor appointment within the next 2–4 weeks.",
        "🥦 Eat more vegetables, fruits, whole grains and cut junk food.",
        "🏋️ Exercise at least 30 minutes a day, 5 days a week.",
        "💧 Drink 8+ glasses of water daily.",
        "⚖️ Work towards maintaining a healthy BMI (18.5–24.9).",
        "🚬 Reduce or eliminate tobacco and alcohol use.",
        "📊 Monitor BP and glucose levels regularly at home.",
        "😌 Reduce stress — try a hobby, music, or spend time with family.",
    ],
    "Low": [
        "✅ Great news! Your risk is low — keep up the healthy habits.",
        "🥗 Continue a balanced diet rich in nutrients.",
        "🏃 Maintain 150 minutes of physical activity per week.",
        "💧 Stay hydrated and maintain a consistent sleep schedule.",
        "📅 Annual health check-ups are still recommended.",
        "🧠 Stay mentally active — read, learn, or solve puzzles.",
        "🤝 Strong social bonds improve overall mental health.",
    ],
}

def show_result(prediction, probability, disease_name):
    st.markdown("<div class='section-header'>📊 Assessment Result</div>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        if prediction == 1:
            st.markdown(f"<div class='result-positive'>⚠️ Positive<br><small>Signs of {disease_name} detected</small></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='result-negative'>✅ Negative<br><small>No {disease_name} detected</small></div>", unsafe_allow_html=True)

    risk_label, risk_type = classify_risk(probability)
    pct = int(probability * 100)

    with col_b:
        st.markdown(f"<div class='metric-card'><div style='color:#a0c4ff;font-size:0.85rem;'>RISK LEVEL</div><div class='risk-{risk_type}' style='margin-top:8px;'>{risk_label}</div></div>", unsafe_allow_html=True)

    with col_c:
        st.markdown(f"<div class='metric-card'><div style='color:#a0c4ff;font-size:0.85rem;'>PROBABILITY SCORE</div><div style='color:#00d4aa;font-size:2rem;font-weight:900;margin-top:5px;'>{pct}%</div></div>", unsafe_allow_html=True)

    st.progress(probability)

    st.markdown("<div class='section-header'>💡 Personalized Health Recommendations</div>", unsafe_allow_html=True)
    level = "High" if probability > 0.70 else ("Medium" if probability > 0.40 else "Low")
    for rec in RECOMMENDATIONS[level]:
        st.markdown(f"<div class='rec-card'>{rec}</div>", unsafe_allow_html=True)

    st.markdown("<br><small style='color:#666;'>⚠️ This tool is for educational purposes only. Always consult a qualified medical professional.</small>", unsafe_allow_html=True)


# ── SIDEBAR ──
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 10px 0;'>
        <div style='font-size:3rem;'>🛡️</div>
        <div style='font-size:1.4rem; font-weight:900; color:#00d4aa;'>HealthGuard AI</div>
        <div style='font-size:0.8rem; color:#a0c4ff; margin-top:4px;'>Disease Risk & Recommendation System</div>
    </div>
    <hr style='border-color:#00d4aa44;'>
    """, unsafe_allow_html=True)

    st.markdown("<div style='color:#00d4aa; font-weight:700; font-size:0.85rem;'>👨‍💻 DEVELOPER</div>", unsafe_allow_html=True)
    st.markdown("<div style='color:#e0e0e0; margin-bottom:4px;'>Ashwani Kumar</div>", unsafe_allow_html=True)
    st.markdown("<div style='color:#a0c4ff; font-size:0.85rem;'>Roll No: 06514803122</div>", unsafe_allow_html=True)
    st.markdown("<div style='color:#a0c4ff; font-size:0.85rem;'>ES-452 | Major Project</div>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color:#00d4aa44;'>", unsafe_allow_html=True)

    st.markdown("<div style='color:#00d4aa; font-weight:700; font-size:0.85rem; margin-bottom:10px;'>🔬 SELECT MODULE</div>", unsafe_allow_html=True)
    disease_selected = st.radio("", ["🩸 Diabetes", "❤️ Heart Disease", "🧠 Parkinson's", "⚖️ BMI Calculator"])

    st.markdown("<hr style='border-color:#00d4aa44;'>", unsafe_allow_html=True)
    st.markdown("<div style='color:#666; font-size:0.78rem; text-align:center;'>Enter parameters in the main panel and click Predict to get your personalised risk report.</div>", unsafe_allow_html=True)


# ── MAIN HEADER ──
st.markdown("<div class='main-title'>🛡️ HealthGuard AI</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Machine Learning Based Disease Risk & Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)


# ── DIABETES ──
def diabetes_prediction():
    st.markdown("<div class='section-header'>🩸 Diabetes Risk Assessment</div>", unsafe_allow_html=True)
    st.markdown("<small style='color:#a0c4ff;'>Fill in all clinical parameters and click Predict.</small>", unsafe_allow_html=True)
    with st.form("diabetes_form"):
        col1, col2 = st.columns(2)
        with col1:
            Pregnancies              = st.number_input("🤰 Number of Pregnancies", min_value=0, step=1)
            BloodPressure            = st.number_input("💉 Blood Pressure (mm Hg)", min_value=0.0)
            Insulin                  = st.number_input("🧪 Insulin Level (mu U/ml)", min_value=0.0)
            DiabetesPedigreeFunction = st.number_input("🧬 Diabetes Pedigree Function", min_value=0.0, format="%.3f")
        with col2:
            Glucose       = st.number_input("🍬 Glucose Level (mg/dL)", min_value=0.0)
            SkinThickness = st.number_input("📏 Skin Thickness (mm)", min_value=0.0)
            BMI           = st.number_input("⚖️ Body Mass Index (BMI)", min_value=0.0, format="%.1f")
            Age           = st.number_input("🎂 Age (years)", min_value=1, step=1)
        submitted = st.form_submit_button("🔍 Analyse Diabetes Risk")
    if submitted:
        with st.spinner("Running ML model..."):
            user_input  = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
            prediction  = diabetes_model.predict([user_input])[0]
            probability = diabetes_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Diabetes")


# ── HEART DISEASE ──
def heart_disease_prediction():
    st.markdown("<div class='section-header'>❤️ Heart Disease Risk Assessment</div>", unsafe_allow_html=True)
    st.markdown("<small style='color:#a0c4ff;'>Fill in all cardiac parameters and click Predict.</small>", unsafe_allow_html=True)
    with st.form("heart_form"):
        col1, col2 = st.columns(2)
        with col1:
            age      = st.number_input("🎂 Age (years)", min_value=1, step=1)
            sex      = st.radio("⚧ Gender", ["Male", "Female"])
            cp       = st.selectbox("💢 Chest Pain Type", [0,1,2,3], format_func=lambda x: {0:"Typical Angina",1:"Atypical Angina",2:"Non-anginal Pain",3:"Asymptomatic"}[x])
            trestbps = st.number_input("💉 Resting Blood Pressure (mm Hg)", min_value=0)
            chol     = st.number_input("🧈 Cholesterol (mg/dL)", min_value=0)
            slope    = st.number_input("📈 Slope of ST Segment (0-2)", min_value=0, max_value=2, step=1)
            thal     = st.number_input("🔬 Thalassemia (1=Normal, 2=Fixed, 3=Reversible)", min_value=0, max_value=3, step=1)
        with col2:
            fbs     = st.radio("🍬 Fasting Blood Sugar > 120 mg/dL", ["Yes", "No"])
            restecg = st.number_input("📉 Resting ECG Results (0-2)", min_value=0, max_value=2, step=1)
            thalach = st.number_input("💓 Max Heart Rate Achieved", min_value=0)
            exang   = st.radio("🏃 Exercise Induced Angina", ["Yes", "No"])
            oldpeak = st.number_input("📉 ST Depression (oldpeak)", min_value=0.0, format="%.1f")
            ca      = st.number_input("🫀 Major Vessels Coloured (0-4)", min_value=0, max_value=4, step=1)
        submitted = st.form_submit_button("🔍 Analyse Heart Disease Risk")
    if submitted:
        with st.spinner("Running ML model..."):
            user_input  = [age, 1 if sex=="Male" else 0, cp, trestbps, chol, 1 if fbs=="Yes" else 0, restecg, thalach, 1 if exang=="Yes" else 0, oldpeak, slope, ca, thal]
            prediction  = hearts_model.predict([user_input])[0]
            probability = hearts_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Heart Disease")


# ── PARKINSON'S ──
def parkinsons_prediction():
    st.markdown("<div class='section-header'>🧠 Parkinson's Disease Risk Assessment</div>", unsafe_allow_html=True)
    st.markdown("<small style='color:#a0c4ff;'>Enter voice biomarker parameters obtained from MDVP analysis.</small>", unsafe_allow_html=True)
    with st.form("parkinsons_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            MDVPFo        = st.number_input('MDVP:Fo(Hz)', format="%.5f")
            MDVPJitter    = st.number_input('MDVP:Jitter(%)', format="%.5f")
            MDVPPPQ       = st.number_input('MDVP:PPQ', format="%.5f")
            MDVPShimmerdb = st.number_input('MDVP:Shimmer(dB)', format="%.3f")
            MDVPAPQ       = st.number_input('MDVP:APQ', format="%.5f")
            HNR           = st.number_input('HNR', format="%.3f")
            spread1       = st.number_input('spread1', format="%.6f")
            PPE           = st.number_input('PPE', format="%.6f")
        with col2:
            MDVPFhi       = st.number_input('MDVP:Fhi(Hz)', format="%.5f")
            MDVPJitterAbs = st.number_input('MDVP:Jitter(Abs)', format="%.8f")
            JitterDDP     = st.number_input('Jitter:DDP', format="%.5f")
            ShimmerAPQ3   = st.number_input('Shimmer:APQ3', format="%.5f")
            ShimmerDDA    = st.number_input('Shimmer:DDA', format="%.5f")
            RPDE          = st.number_input('RPDE', format="%.6f")
            spread2       = st.number_input('spread2', format="%.6f")
        with col3:
            MDVPFlo     = st.number_input('MDVP:Flo(Hz)', format="%.5f")
            MDVPRAP     = st.number_input('MDVP:RAP', format="%.5f")
            MDVPShimmer = st.number_input('MDVP:Shimmer', format="%.5f")
            ShimmerAPQ5 = st.number_input('Shimmer:APQ5', format="%.5f")
            NHR         = st.number_input('NHR', format="%.5f")
            DFA         = st.number_input('DFA', format="%.6f")
            D2          = st.number_input('D2', format="%.6f")
        submitted = st.form_submit_button("🔍 Analyse Parkinson's Risk")
    if submitted:
        with st.spinner("Running ML model..."):
            user_input  = [MDVPFo,MDVPFhi,MDVPFlo,MDVPJitter,MDVPJitterAbs,MDVPRAP,MDVPPPQ,JitterDDP,MDVPShimmer,MDVPShimmerdb,ShimmerAPQ3,ShimmerAPQ5,MDVPAPQ,ShimmerDDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE]
            user_input  = [float(x) for x in user_input]
            prediction  = parkinsons_model.predict([user_input])[0]
            probability = parkinsons_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Parkinson's Disease")


# ── BMI CALCULATOR (EXTRA UNIQUE FEATURE) ──
def bmi_calculator():
    st.markdown("<div class='section-header'>⚖️ BMI Calculator & Health Analyser</div>", unsafe_allow_html=True)
    st.markdown("<small style='color:#a0c4ff;'>Calculate your Body Mass Index and get a personalised health analysis.</small>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input("⚖️ Weight (kg)", min_value=1.0, max_value=300.0, value=70.0, step=0.5)
        height = st.number_input("📏 Height (cm)", min_value=50.0, max_value=250.0, value=170.0, step=0.5)
        age    = st.number_input("🎂 Age (years)", min_value=1, max_value=120, value=25, step=1)
        gender = st.radio("⚧ Gender", ["Male", "Female"])
    with col2:
        activity = st.selectbox("🏃 Activity Level", [
            "Sedentary (little/no exercise)",
            "Lightly active (1-3 days/week)",
            "Moderately active (3-5 days/week)",
            "Very active (6-7 days/week)",
            "Super active (physical job)"
        ])

    if st.button("⚖️ Calculate BMI & Analyse"):
        height_m = height / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
            color = "#a0c4ff"
            advice = "You need to gain weight. Eat more protein-rich and calorie-dense foods."
        elif bmi < 25:
            category = "Normal Weight ✅"
            color = "#00d4aa"
            advice = "You have a healthy BMI! Maintain your current diet and exercise routine."
        elif bmi < 30:
            category = "Overweight"
            color = "#ffd580"
            advice = "Consider reducing calorie intake and increasing physical activity."
        else:
            category = "Obese"
            color = "#ff4444"
            advice = "Please consult a doctor. Obesity increases risk of diabetes, heart disease and more."

        # BMI Display
        st.markdown(f"""
        <div class='metric-card' style='margin-top:20px;'>
            <div style='color:#a0c4ff; font-size:0.9rem;'>YOUR BMI SCORE</div>
            <div style='color:{color}; font-size:3.5rem; font-weight:900;'>{bmi:.1f}</div>
            <div style='color:{color}; font-size:1.2rem; font-weight:700;'>{category}</div>
        </div>
        """, unsafe_allow_html=True)

        # BMI Scale
        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b, col_c, col_d = st.columns(4)
        col_a.markdown("<div style='background:#a0c4ff33;border-radius:8px;padding:8px;text-align:center;color:#a0c4ff;font-size:0.8rem;'><b>Underweight</b><br>< 18.5</div>", unsafe_allow_html=True)
        col_b.markdown("<div style='background:#00d4aa33;border-radius:8px;padding:8px;text-align:center;color:#00d4aa;font-size:0.8rem;'><b>Normal</b><br>18.5 – 24.9</div>", unsafe_allow_html=True)
        col_c.markdown("<div style='background:#ffd58033;border-radius:8px;padding:8px;text-align:center;color:#ffd580;font-size:0.8rem;'><b>Overweight</b><br>25 – 29.9</div>", unsafe_allow_html=True)
        col_d.markdown("<div style='background:#ff444433;border-radius:8px;padding:8px;text-align:center;color:#ff4444;font-size:0.8rem;'><b>Obese</b><br>> 30</div>", unsafe_allow_html=True)

        st.markdown(f"<br><div class='rec-card'>💡 {advice}</div>", unsafe_allow_html=True)

        # Calorie Estimate
        if gender == "Male":
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161

        multipliers = [1.2, 1.375, 1.55, 1.725, 1.9]
        activity_idx = ["Sedentary","Lightly","Moderately","Very","Super"].index(activity.split()[0])
        calories = bmr * multipliers[activity_idx]

        st.markdown("<div class='section-header'>🔥 Daily Calorie Requirement</div>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        c1.markdown(f"<div class='metric-card'><div style='color:#a0c4ff;font-size:0.8rem;'>WEIGHT LOSS</div><div style='color:#ff8888;font-size:1.6rem;font-weight:800;'>{int(calories-500)}</div><div style='color:#666;font-size:0.75rem;'>kcal/day</div></div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='metric-card'><div style='color:#a0c4ff;font-size:0.8rem;'>MAINTENANCE</div><div style='color:#00d4aa;font-size:1.6rem;font-weight:800;'>{int(calories)}</div><div style='color:#666;font-size:0.75rem;'>kcal/day</div></div>", unsafe_allow_html=True)
        c3.markdown(f"<div class='metric-card'><div style='color:#a0c4ff;font-size:0.8rem;'>WEIGHT GAIN</div><div style='color:#aaffaa;font-size:1.6rem;font-weight:800;'>{int(calories+500)}</div><div style='color:#666;font-size:0.75rem;'>kcal/day</div></div>", unsafe_allow_html=True)


# ── ROUTING ──
if "Diabetes" in disease_selected:
    diabetes_prediction()
elif "Heart" in disease_selected:
    heart_disease_prediction()
elif "Parkinson" in disease_selected:
    parkinsons_prediction()
elif "BMI" in disease_selected:
    bmi_calculator()
