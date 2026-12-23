import os
import requests
import streamlit as st

st.set_page_config(
    page_title="Insurance Premium Category Predictor",
    page_icon=None,
    layout="centered",
)

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.markdown(
    """
    <style>
        .block-container {
            max-width: 780px;
            padding-top: 2.25rem;
            padding-bottom: 3rem;
        }
        .hero-card {
            background: linear-gradient(135deg, #1b1528 0%, #2e1d36 100%);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 18px;
            padding: 1.6rem 1.8rem;
            color: #ffffff;
            margin-bottom: 1.5rem;
        }
        .hero-eyebrow {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: #f3a6c0;
            margin-bottom: 0.45rem;
        }
        .hero-title {
            font-size: 1.85rem;
            font-weight: 700;
            line-height: 1.2;
            margin: 0;
        }
        .hero-subtitle {
            color: rgba(255, 255, 255, 0.78);
            font-size: 0.95rem;
            margin-top: 0.5rem;
            margin-bottom: 0;
        }
        .section-label {
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #9ca3af;
            margin: 1rem 0 0.55rem;
        }
        .result-banner {
            background: linear-gradient(135deg, #1e1b2e 0%, #262138 100%);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            margin-top: 1.25rem;
            margin-bottom: 1rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .result-eyebrow {
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #a1a1aa;
            margin-bottom: 0.25rem;
        }
        .result-title {
            font-size: 1.9rem;
            font-weight: 800;
            color: #ffffff;
            line-height: 1.15;
            margin: 0;
        }
        .tier-badge {
            padding: 0.4rem 0.95rem;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }
        .kpi-card {
            background: #1a1c24;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 14px;
            padding: 1rem 1.15rem;
            margin-bottom: 0.75rem;
        }
        .kpi-label {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #9ca3af;
            margin-bottom: 0.35rem;
        }
        .kpi-value {
            font-size: 1.55rem;
            font-weight: 700;
            color: #f9fafb;
            line-height: 1.2;
        }
        .kpi-sub {
            font-size: 0.78rem;
            color: #9ca3af;
            margin-top: 0.2rem;
        }
        .prob-row {
            background: #1a1c24;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 14px;
            padding: 0.95rem 1.15rem;
            margin-bottom: 0.65rem;
        }
        .prob-header {
            display: flex;
            justify-content: space-between;
            font-size: 0.9rem;
            font-weight: 600;
            color: #f3f4f6;
            margin-bottom: 0.45rem;
        }
        .prob-track {
            width: 100%;
            height: 10px;
            background: rgba(255, 255, 255, 0.08);
            border-radius: 999px;
            overflow: hidden;
        }
        .prob-fill {
            height: 100%;
            border-radius: 999px;
        }
        div.stButton > button[kind="primary"] {
            width: 100%;
            border-radius: 12px;
            padding: 0.72rem 1.2rem;
            font-weight: 600;
            background: linear-gradient(90deg, #c72f60 0%, #e95783 100%);
            border: none;
        }
        div.stButton > button[kind="primary"]:hover {
            filter: brightness(1.04);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero-card">'
    '<div class="hero-eyebrow">Risk Scoring Workspace</div>'
    '<h1 class="hero-title">Insurance Premium Category Predictor</h1>'
    '<p class="hero-subtitle">Submit applicant demographics and income details to estimate tier placement and confidence.</p>'
    "</div>",
    unsafe_allow_html=True,
)

with st.form("prediction_form", clear_on_submit=False):
    st.markdown('<div class="section-label">Applicant Profile</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=1, max_value=119, value=30, step=1)
        city = st.text_input("City", value="Mumbai")
    with col2:
        occupation = st.selectbox(
            "Occupation",
            [
                "private_job",
                "government_job",
                "business_owner",
                "freelancer",
                "student",
                "retired",
                "unemployed",
            ],
            format_func=lambda v: v.replace("_", " ").title(),
        )
        smoker_label = st.selectbox("Smoking Status", options=["Non-smoker", "Smoker"])
        smoker = smoker_label == "Smoker"

    st.markdown('<div class="section-label">Biometrics & Income</div>', unsafe_allow_html=True)
    col3, col4, col5 = st.columns(3)
    with col3:
        weight = st.number_input("Weight (kg)", min_value=1.0, max_value=300.0, value=65.0, step=0.5)
    with col4:
        height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7, step=0.01)
    with col5:
        income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, max_value=500.0, value=10.0, step=0.5)

    submitted = st.form_submit_button("Predict Premium Category", type="primary")

if submitted:
    bmi = round(weight / (height ** 2), 1)
    input_data = {
        "age": int(age),
        "weight": float(weight),
        "height": float(height),
        "income_lpa": float(income_lpa),
        "smoker": bool(smoker),
        "city": city.strip(),
        "occupation": occupation,
    }

    try:
        with st.spinner("Evaluating risk profile..."):
            response = requests.post(API_URL, json=input_data, timeout=15)

        if response.status_code == 200:
            result = response.json()
            prediction = result.get("response", result)
            if "predicted_category" in prediction:
                category = str(prediction.get("predicted_category", "Unknown"))
                confidence = float(prediction.get("confidence", 0.0))
                probabilities = prediction.get("class_probabilities", {})

                tier_styles = {
                    "low": ("#10b981", "rgba(16, 185, 129, 0.16)", "Standard Risk"),
                    "medium": ("#f59e0b", "rgba(245, 158, 11, 0.16)", "Moderate Risk"),
                    "high": ("#ef4444", "rgba(239, 68, 68, 0.16)", "Elevated Risk"),
                }
                accent, badge_bg, risk_tag = tier_styles.get(
                    category.strip().lower(),
                    ("#e95783", "rgba(233, 87, 131, 0.16)", "Assessed Tier"),
                )

                if bmi < 18.5:
                    bmi_status = "Underweight"
                elif bmi < 25:
                    bmi_status = "Normal weight"
                elif bmi < 30:
                    bmi_status = "Overweight"
                else:
                    bmi_status = "Obese"

                conf_pct = confidence * 100 if confidence <= 1 else confidence

                st.markdown(
                    f'<div class="result-banner" style="border-left: 5px solid {accent};">'
                    f'<div><div class="result-eyebrow">Predicted Premium Tier</div>'
                    f'<div class="result-title">{category}</div></div>'
                    f'<div class="tier-badge" style="color: {accent}; background: {badge_bg}; border: 1px solid {accent};">'
                    f"{risk_tag}</div></div>",
                    unsafe_allow_html=True,
                )

                m1, m2, m3 = st.columns(3)
                with m1:
                    st.markdown(
                        f'<div class="kpi-card"><div class="kpi-label">Model Confidence</div>'
                        f'<div class="kpi-value" style="color: {accent};">{conf_pct:.1f}%</div>'
                        f'<div class="kpi-sub">Prediction certainty</div></div>',
                        unsafe_allow_html=True,
                    )
                with m2:
                    st.markdown(
                        f'<div class="kpi-card"><div class="kpi-label">Calculated BMI</div>'
                        f'<div class="kpi-value">{bmi:.1f}</div>'
                        f'<div class="kpi-sub">{bmi_status}</div></div>',
                        unsafe_allow_html=True,
                    )
                with m3:
                    st.markdown(
                        f'<div class="kpi-card"><div class="kpi-label">Annual Income</div>'
                        f'<div class="kpi-value">INR {income_lpa:.1f}L</div>'
                        f'<div class="kpi-sub">{city.strip().title()}</div></div>',
                        unsafe_allow_html=True,
                    )

                if isinstance(probabilities, dict) and probabilities:
                    st.markdown('<div class="section-label">Class Probability Breakdown</div>', unsafe_allow_html=True)
                    normalized = {
                        str(k): float(v) * 100 if float(v) <= 1 else float(v)
                        for k, v in probabilities.items()
                    }
                    sorted_probs = sorted(normalized.items(), key=lambda x: x[1], reverse=True)

                    for label, pct in sorted_probs:
                        bar_color = tier_styles.get(label.strip().lower(), ("#e95783", "", ""))[0]
                        clamped_pct = min(max(pct, 0.0), 100.0)
                        st.markdown(
                            f'<div class="prob-row">'
                            f'<div class="prob-header"><span>{label}</span><span>{pct:.2f}%</span></div>'
                            f'<div class="prob-track"><div class="prob-fill" style="width: {clamped_pct:.2f}%; background: {bar_color};"></div></div>'
                            f"</div>",
                            unsafe_allow_html=True,
                        )

                    with st.expander("View Chart & Raw Table", expanded=False):
                        st.bar_chart(normalized, height=220)
                        st.dataframe(
                            [{"Category": k, "Probability (%)": round(v, 2)} for k, v in sorted_probs],
                            use_container_width=True,
                            hide_index=True,
                        )
            else:
                st.error("Unexpected response payload from prediction API.")
                st.json(result)
        else:
            st.error(f"API request failed with status {response.status_code}.")
            try:
                st.json(response.json())
            except ValueError:
                st.code(response.text)

    except requests.exceptions.ConnectionError:
        st.error("Unable to connect to the FastAPI server. Verify that the backend is running and API_URL is reachable.")
    except requests.exceptions.Timeout:
        st.error("The prediction request timed out. Please try again.")
    except requests.exceptions.RequestException as exc:
        st.error(f"Request error: {exc}")