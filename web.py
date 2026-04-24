import os
import pickle
import streamlit as st

st.set_page_config(
    page_title='HealthGuard AI – Disease Risk & Recommendation System',
    layout='wide',
    page_icon='🛡️'
)

BASE = os.path.join(os.getcwd(), "saved-models")
diabetes_model   = pickle.load(open(os.path.join(BASE, "diabetes_model.sav"),  'rb'))
parkinsons_model = pickle.load(open(os.path.join(BASE, "parkinsons_model.sav"), 'rb'))
hearts_model     = pickle.load(open(os.path.join(BASE, "hearts_model.sav"),    'rb'))

def classify_risk(probability):
    if probability > 0.70:
        return "🔴 High Risk", "error"
    elif probability > 0.40:
        return "🟡 Medium Risk", "warning"
    else:
        return "🟢 Low Risk", "success"

RECOMMENDATIONS = {
    "High": [
        "🏥 **Consult a doctor or specialist immediately.**",
        "💊 Follow prescribed medication and treatment plans strictly.",
        "🚭 Quit smoking and avoid alcohol completely.",
        "🥗 Adopt a strict low-sugar, low-fat, low-sodium diet.",
        "🏃 Engage in light physical activity as approved by your doctor.",
        "📅 Schedule regular health check-ups every 1–3 months.",
        "😴 Ensure 7–8 hours of quality sleep every night.",
        "🧘 Practice stress-reduction techniques (yoga, meditation).",
    ],
    "Medium": [
        "🩺 Schedule a doctor appointment within the next 2–4 weeks.",
        "🥦 Improve your diet: more vegetables, fruits, and whole grains.",
        "🏋️ Exercise at least 30 minutes a day, 5 days a week.",
        "💧 Stay well-hydrated – drink 8+ glasses of water daily.",
        "⚖️ Work towards achieving or maintaining a healthy BMI.",
        "🚬 Reduce or eliminate tobacco and alcohol use.",
        "📊 Monitor your health metrics (BP, glucose) regularly at home.",
        "😌 Reduce stress through hobbies, socialising, or relaxation.",
    ],
    "Low": [
        "✅ Great news! Keep up your current healthy lifestyle.",
        "🥗 Continue eating a balanced, nutritious diet.",
        "🏃 Maintain regular physical activity (150 min/week recommended).",
        "💧 Stay hydrated and sleep well.",
        "📅 Go for annual health check-ups as a preventive measure.",
        "🧠 Stay mentally active – reading, puzzles, or learning new skills.",
        "🤝 Maintain strong social connections for emotional well-being.",
    ],
}

def show_result(prediction, probability, disease_name):
    st.markdown("---")
    st.subheader("📊 Assessment Result")
    col_a, col_b = st.columns(2)
    with col_a:
        if prediction == 1:
            st.error(f"**Diagnosis:** Positive – signs of {disease_name} detected.")
        else:
            st.success(f"**Diagnosis:** Negative – no {disease_name} detected.")
    risk_label, risk_type = classify_risk(probability)
    with col_b:
        pct = int(probability * 100)
        getattr(st, risk_type)(f"**Risk Level:** {risk_label}  \n**Probability Score:** {pct}%")
    st.progress(probability)
    st.markdown("---")
    st.subheader("💡 Personalized Health Recommendations")
    if probability > 0.70:
        level = "High"
    elif probability > 0.40:
        level = "Medium"
    else:
        level = "Low"
    for rec in RECOMMENDATIONS[level]:
        st.markdown(f"- {rec}")
    st.caption("⚠️ *This tool is for informational purposes only. Always consult a qualified medical professional.*")

# ── SIDEBAR ──
with st.sidebar:
    st.title("🛡️ HealthGuard AI")
    st.markdown("*ML-Based Disease Risk & Recommendation System*")
    st.markdown("**Developer:** Ashwani Kumar")
    st.markdown("**Roll No:** 06514803122")
    st.markdown("---")
    st.markdown("### 🔬 Select Disease Module")
    disease_selected = st.radio(
        "",
        ["🩸 Diabetes", "❤️ Heart Disease", "🧠 Parkinson's"],
        index=0
    )
    st.markdown("---")
    st.info("Enter health parameters in the main panel and click Predict.")

# ── MAIN HEADER ──
st.markdown(
    "<h1 style='text-align:center; color:#2E86AB;'>🛡️ HealthGuard AI</h1>"
    "<h4 style='text-align:center; color:#555;'>Machine Learning Based Disease Risk & Recommendation System</h4>"
    "<hr>",
    unsafe_allow_html=True
)

# ── DIABETES ──
def diabetes_prediction():
    st.title('🩸 Diabetes Risk Assessment')
    st.markdown("Enter the patient's clinical parameters below:")
    with st.form("diabetes_form"):
        col1, col2 = st.columns(2)
        with col1:
            Pregnancies              = st.number_input("Number of Pregnancies", min_value=0, step=1)
            BloodPressure            = st.number_input("Blood Pressure (mm Hg)", min_value=0.0)
            Insulin                  = st.number_input("Insulin Level (mu U/ml)", min_value=0.0)
            DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function", min_value=0.0)
        with col2:
            Glucose       = st.number_input("Glucose Level (mg/dL)", min_value=0.0)
            SkinThickness = st.number_input("Skin Thickness (mm)", min_value=0.0)
            BMI           = st.number_input("Body Mass Index (BMI)", min_value=0.0)
            Age           = st.number_input("Age (years)", min_value=1, step=1)
        submitted = st.form_submit_button("🔍 Predict Diabetes Risk")
    if submitted:
        with st.spinner("Analysing your parameters..."):
            user_input  = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
            prediction  = diabetes_model.predict([user_input])[0]
            probability = diabetes_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Diabetes")

# ── HEART DISEASE ──
def heart_disease_prediction():
    st.title("❤️ Heart Disease Risk Assessment")
    st.markdown("Enter the patient's cardiac parameters below:")
    with st.form("heart_form"):
        col1, col2 = st.columns(2)
        with col1:
            age      = st.number_input("Age (years)", min_value=1, step=1)
            sex      = st.radio("Gender", ["Male", "Female"])
            cp       = st.number_input("Chest Pain Type (0–3)", min_value=0, max_value=3, step=1)
            trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=0)
            chol     = st.number_input("Cholesterol (mg/dL)", min_value=0)
            slope    = st.number_input("Slope of Peak Exercise ST Segment (0-2)", min_value=0, max_value=2, step=1)
            thal     = st.number_input("Thalassemia (1=Normal, 2=Fixed, 3=Reversible)", min_value=0, max_value=3, step=1)
        with col2:
            fbs     = st.radio("Fasting Blood Sugar > 120 mg/dL", ["Yes", "No"])
            restecg = st.number_input("Resting ECG Results (0-2)", min_value=0, max_value=2, step=1)
            thalach = st.number_input("Max Heart Rate Achieved", min_value=0)
            exang   = st.radio("Exercise Induced Angina", ["Yes", "No"])
            oldpeak = st.number_input("ST Depression (oldpeak)", min_value=0.0)
            ca      = st.number_input("Number of Major Vessels (0-4)", min_value=0, max_value=4, step=1)
        submitted = st.form_submit_button("🔍 Predict Heart Disease Risk")
    if submitted:
        with st.spinner("Processing cardiac parameters..."):
            user_input  = [age, 1 if sex=="Male" else 0, cp, trestbps, chol, 1 if fbs=="Yes" else 0, restecg, thalach, 1 if exang=="Yes" else 0, oldpeak, slope, ca, thal]
            prediction  = hearts_model.predict([user_input])[0]
            probability = hearts_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Heart Disease")

# ── PARKINSON'S ──
def parkinsons_prediction():
    st.title("🧠 Parkinson's Disease Risk Assessment")
    st.markdown("Enter the patient's voice biomarker parameters below:")
    with st.form("parkinsons_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            MDVPFo        = st.number_input('MDVP:Fo(Hz)')
            MDVPJitter    = st.number_input('MDVP:Jitter(%)')
            MDVPPPQ       = st.number_input('MDVP:PPQ')
            MDVPShimmerdb = st.number_input('MDVP:Shimmer(dB)')
            MDVPAPQ       = st.number_input('MDVP:APQ')
            HNR           = st.number_input('HNR')
            spread1       = st.number_input('spread1')
            PPE           = st.number_input('PPE')
        with col2:
            MDVPFhi       = st.number_input('MDVP:Fhi(Hz)')
            MDVPJitterAbs = st.number_input('MDVP:Jitter(Abs)')
            JitterDDP     = st.number_input('Jitter:DDP')
            ShimmerAPQ3   = st.number_input('Shimmer:APQ3')
            ShimmerDDA    = st.number_input('Shimmer:DDA')
            RPDE          = st.number_input('RPDE')
            spread2       = st.number_input('spread2')
        with col3:
            MDVPFlo     = st.number_input('MDVP:Flo(Hz)')
            MDVPRAP     = st.number_input('MDVP:RAP')
            MDVPShimmer = st.number_input('MDVP:Shimmer')
            ShimmerAPQ5 = st.number_input('Shimmer:APQ5')
            NHR         = st.number_input('NHR')
            DFA         = st.number_input('DFA')
            D2          = st.number_input('D2')
        submitted = st.form_submit_button("🔍 Predict Parkinson's Risk")
    if submitted:
        with st.spinner("Analysing voice biomarkers..."):
            user_input  = [MDVPFo, MDVPFhi, MDVPFlo, MDVPJitter, MDVPJitterAbs, MDVPRAP, MDVPPPQ, JitterDDP, MDVPShimmer, MDVPShimmerdb, ShimmerAPQ3, ShimmerAPQ5, MDVPAPQ, ShimmerDDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
            user_input  = [float(x) for x in user_input]
            prediction  = parkinsons_model.predict([user_input])[0]
            probability = parkinsons_model.predict_proba([user_input])[0][1]
        show_result(prediction, probability, "Parkinson's Disease")

# ── ROUTING ──
if "Diabetes" in disease_selected:
    diabetes_prediction()
elif "Heart" in disease_selected:
    heart_disease_prediction()
elif "Parkinson" in disease_selected:
    parkinsons_prediction()
