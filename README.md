# 🛡️ HealthGuard AI — ML Based Disease Risk & Recommendation System

> **ES-452 | Minor Project | B.Tech Computer Science**

A smart, web-based healthcare assistant that predicts disease risk using Machine Learning and provides personalized health recommendations based on the user's medical parameters.

---

## 🌐 Live Demo
🔗 [Click here to view the deployed app](https://share.streamlit.io)

---

## 👤 Developer
| Field | Details |
|---|---|
| **Name** | Ashwani Kumar |
| **Roll No** | 06514803122 |
| **Subject** | ES-452 – Minor Project |

---

## 🚀 Features

- 🩸 **Diabetes Risk Assessment** — Predict diabetes risk using clinical parameters
- ❤️ **Heart Disease Risk Assessment** — Assess cardiac risk using medical indicators
- 🧠 **Parkinson's Disease Risk Assessment** — Analyze voice biomarkers to detect Parkinson's risk
- 🔴🟡🟢 **Risk Level Classification** — High / Medium / Low risk based on prediction probability
- 💡 **Personalized Health Recommendations** — Tailored suggestions based on risk level
- 📊 **Probability Score** — Shows exact disease probability percentage

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| Streamlit | Web application framework |
| Scikit-learn | Machine Learning models |
| Pickle | Pre-trained model loading |
| Pandas & NumPy | Data handling |

---

## 🤖 ML Models Used

| Disease | Algorithm | Dataset |
|---|---|---|
| Diabetes | Random Forest Classifier | Pima Indians Diabetes Dataset |
| Heart Disease | Logistic Regression | Cleveland Heart Disease Dataset |
| Parkinson's | Decision Tree Classifier | UCI Parkinson's Dataset |

---

## ⚙️ How Risk Classification Works

```
Prediction Probability > 0.70  →  🔴 High Risk
Prediction Probability > 0.40  →  🟡 Medium Risk
Prediction Probability ≤ 0.40  →  🟢 Low Risk
```

---

## 🔧 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/HealthGuardAI.git
cd HealthGuardAI
```

### 2. Install required packages
```bash
pip install streamlit scikit-learn
```

### 3. Run the application
```bash
python -m streamlit run web.py
```

### 4. Open in browser
```
http://localhost:8501
```

---

## 📁 Project Structure

```
HealthGuardAI/
│
├── web.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── saved-models/           # Pre-trained ML models
│   ├── diabetes_model.sav
│   ├── hearts_model.sav
│   ├── parkinsons_model.sav
│   ├── diabetes.ipynb
│   ├── hearts.ipynb
│   └── parkinsons.ipynb
│
└── datasets/               # Training datasets
    ├── diabetes.csv
    ├── heart.csv
    └── parkinsons.csv
```

---

## 💡 Recommendation System

| Risk Level | Recommendations |
|---|---|
| 🔴 High Risk | Immediate doctor consultation, strict diet, medication |
| 🟡 Medium Risk | Doctor appointment, diet improvement, regular exercise |
| 🟢 Low Risk | Maintain healthy lifestyle, annual check-ups |

---

## ⚠️ Disclaimer
This application is for **educational and informational purposes only**. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider.

---

## 🙏 Acknowledgments
- UCI Machine Learning Repository for datasets
- Streamlit for the web framework
- Scikit-learn for ML tools
- Open-source community for support and libraries
