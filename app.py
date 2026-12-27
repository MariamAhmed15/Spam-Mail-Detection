"""Streamlit application for spam email detection."""

import pickle
from pathlib import Path

import streamlit as st

from text_preprocessing import clean_text


PROJECT_DIR = Path(__file__).resolve().parent
MODEL_PATH = PROJECT_DIR / "model" / "spam_classifier.pkl"
VECTORIZER_PATH = PROJECT_DIR / "model" / "tfidf_vectorizer.pkl"


@st.cache_resource
def load_artifacts():
    """Load the trained classifier and fitted vectorizer."""
    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        raise FileNotFoundError(
            "Model files are missing. Run the notebook to create them."
        )
    with MODEL_PATH.open("rb") as model_file:
        model = pickle.load(model_file)
    with VECTORIZER_PATH.open("rb") as vectorizer_file:
        vectorizer = pickle.load(vectorizer_file)
    return model, vectorizer


def clear_input() -> None:
    """Reset the message text area."""
    st.session_state.message = ""


def predict_message(message: str, model, vectorizer):
    """Clean a message, transform it, and return the label and probability."""
    cleaned_message = clean_text(message)
    features = vectorizer.transform([cleaned_message])
    prediction = int(model.predict(features)[0])
    probabilities = model.predict_proba(features)[0]
    spam_index = list(model.classes_).index(1)
    return prediction, float(probabilities[spam_index])


st.set_page_config(
    page_title="Spam Email Detection",
    page_icon="✉",
    layout="centered",
)

st.markdown(
    """
    <style>
    .main { background: #f7f9fc; }
    .stTextArea textarea { border-radius: 10px; }
    div.stButton > button { border-radius: 8px; font-weight: 600; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("✉ Spam Email Detection")
st.write(
    "Paste an email or SMS message below. The model will classify it as "
    "**Spam** or **Ham** (legitimate)."
)

message = st.text_area(
    "Email or message",
    key="message",
    height=180,
    placeholder="Paste your message here...",
)

col1, col2 = st.columns([1, 1])
with col1:
    predict_clicked = st.button("Predict", type="primary", use_container_width=True)
with col2:
    st.button(
        "Clear",
        on_click=clear_input,
        use_container_width=True,
    )

if predict_clicked:
    if not message.strip():
        st.warning("Please enter an email or message before predicting.")
    else:
        try:
            model, vectorizer = load_artifacts()
            prediction, spam_probability = predict_message(
                message, model, vectorizer
            )

            if prediction == 1:
                st.error("**Prediction: Spam**")
                confidence = spam_probability
            else:
                st.success("**Prediction: Ham**")
                confidence = 1.0 - spam_probability

            st.progress(min(max(confidence, 0.0), 1.0))
            st.caption(f"Prediction confidence: {confidence:.1%}")
        except FileNotFoundError as error:
            st.error(str(error))
        except Exception as error:
            st.error(f"Prediction failed: {error}")

st.divider()
st.caption(
    "This project uses TF-IDF features and a trained classification model. "
    "Predictions are helpful but not guaranteed."
)
