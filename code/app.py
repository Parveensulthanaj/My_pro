
import streamlit as st
import tensorflow as tf
import numpy as np
import json
import pandas as pd
from PIL import Image
from datetime import datetime

# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Industrial Quality Inspection",
    page_icon="🏭",
    layout="wide"
)

st.title("Industrial Quality Inspection Dashboard")
st.caption("Self-Learning Machine Learning System")

# ---------------------------------------
# CUSTOM STYLE
# ---------------------------------------

# ---------------------------------------
# BRIGHT DASHBOARD THEME
# ---------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F3F6FC;
    color: #172554;
}

/* Main content */
.block-container {
    padding: 2rem 3rem;
}

/* Headings */
h1 {
    color: #173B75 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #244A7C !important;
}

/* Normal text */
p, label, span {
    color: #334155;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border-left: 5px solid #3182CE;
    box-shadow: 0 3px 12px rgba(0,0,0,0.07);
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #1463C5 !important;
    font-size: 32px !important;
    font-weight: 800 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #475569 !important;
    font-weight: 600 !important;
}

/* Upload section */
[data-testid="stFileUploader"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #CBD5E1;
}

/* Buttons */
.stButton > button {
    background-color: #2563EB;
    color: white !important;
    border-radius: 9px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E5EDFA;
}

/* Success */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #CBD5E1;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------
# SESSION COUNTERS
# ---------------------------------------

if "good_count" not in st.session_state:
    st.session_state.good_count = 0

if "defective_count" not in st.session_state:
    st.session_state.defective_count = 0

if "unknown_count" not in st.session_state:
    st.session_state.unknown_count = 0

if "inspection_history" not in st.session_state:
    st.session_state.inspection_history = []


# ---------------------------------------
# LOAD TRAINED MODEL
# ---------------------------------------

@st.cache_resource
def load_model():

    model = tf.keras.models.load_model(
        "models/quality_model.keras"
    )

    with open("models/class_names.json", "r") as file:
        class_names = json.load(file)

    return model, class_names


try:
    model, class_names = load_model()

except Exception as error:

    st.error("Model loading failed.")
    st.code(str(error))
    st.stop()


# ---------------------------------------
# CONFIDENCE THRESHOLD
# ---------------------------------------

st.sidebar.header("Inspection Settings")

threshold = st.sidebar.slider(
    "Minimum confidence (%)",
    min_value=50,
    max_value=99,
    value=75,
    step=1
)

st.sidebar.info(
    "Predictions below this confidence "
    "are automatically rejected as UNKNOWN."
)


# ---------------------------------------
# DASHBOARD COUNTERS
# ---------------------------------------

good = st.session_state.good_count
defective = st.session_state.defective_count
unknown = st.session_state.unknown_count

total_rejected = defective + unknown
total_inspected = good + total_rejected

yield_percentage = (
    good / total_inspected * 100
    if total_inspected > 0 else 0
)

st.subheader("Inspection Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("GOOD Products", good)

with c2:
    st.metric("DEFECTIVE Products", defective)

with c3:
    st.metric("UNKNOWN / Rejected", unknown)

with c4:
    st.metric("Total Inspected", total_inspected)

st.metric("Good Product Yield", f"{yield_percentage:.2f}%")


# ---------------------------------------
# PRODUCT IMAGE UPLOAD
# ---------------------------------------

st.divider()

st.subheader("Upload Product for Inspection")

uploaded_file = st.file_uploader(
    "Choose a bottle or other object image",
    type=["jpg", "jpeg", "png"]
)


# ---------------------------------------
# INSPECT PRODUCT
# ---------------------------------------

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            image,
            caption="Uploaded Product",
            use_container_width=True
        )

    with col2:

        st.write("### Product Analysis")

        st.write("Model: MobileNetV2")

        st.write("Classes:", ", ".join(class_names))

        inspect_button = st.button(
            "Inspect Product",
            type="primary",
            use_container_width=True
        )

        if inspect_button:

            # Prepare image

            resized_image = image.resize((224, 224))

            image_array = np.array(
                resized_image,
                dtype=np.float32
            )

            image_array = np.expand_dims(
                image_array,
                axis=0
            )

            # ML prediction

            predictions = model.predict(
                image_array,
                verbose=0
            )[0]

            predicted_index = int(np.argmax(predictions))

            predicted_class = class_names[predicted_index]

            confidence = float(
                predictions[predicted_index]
            ) * 100

            predicted_class = predicted_class.strip().lower()

            # --------------------------------
            # DECISION LOGIC
            # --------------------------------

            if predicted_class == "good" and confidence >= threshold:

                result = "GOOD"
                st.session_state.good_count += 1

            elif predicted_class == "defective" and confidence >= threshold:

                result = "DEFECTIVE"
                st.session_state.defective_count += 1

            else:

                # Unknown class OR low confidence

                result = "UNKNOWN / REJECTED"
                st.session_state.unknown_count += 1

            # --------------------------------
            # DISPLAY INSPECTION RESULT
            # --------------------------------

            st.subheader("Inspection Result")

            if result == "GOOD":

                st.success("OK - Product Accepted")

            elif result == "DEFECTIVE":

                st.error("NG - Defective Product Rejected")

            else:

                st.warning(
                    "UNKNOWN - Unidentified Product Rejected"
                )

            st.metric(
                "Prediction Confidence",
                f"{confidence:.2f}%"
            )

            st.progress(
                min(int(confidence), 100)
            )

            st.write("Predicted class:", predicted_class.upper())

            st.write("Final decision:", result)

            # --------------------------------
            # SAVE INSPECTION HISTORY
            # --------------------------------

            st.session_state.inspection_history.append({

                "Time": datetime.now().strftime("%H:%M:%S"),

                "Product": uploaded_file.name,

                "Prediction": predicted_class.upper(),

                "Decision": result,

                "Confidence": round(confidence, 2)

            })

            st.success("Inspection recorded successfully!")


# ---------------------------------------
# RECENT INSPECTION HISTORY
# ---------------------------------------

st.divider()

st.subheader("Recent Inspection History")

if st.session_state.inspection_history:

    history_df = pd.DataFrame(
        st.session_state.inspection_history
    )

    st.dataframe(
        history_df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No products inspected yet.")


# ---------------------------------------
# RESET COUNTERS
# ---------------------------------------

st.divider()

if st.button("Reset Inspection Data"):

    st.session_state.good_count = 0
    st.session_state.defective_count = 0
    st.session_state.unknown_count = 0
    st.session_state.inspection_history = []

    st.rerun()


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.caption(
    "Industrial Quality Inspection | "
    "Machine Learning Based Product Classification"
)
