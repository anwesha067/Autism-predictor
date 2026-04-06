import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("Autism Prediction App")
st.write("Enter the details below:")

# Inputs
A1 = st.number_input("A1 Score", min_value=0, max_value=1, step=1)
A2 = st.number_input("A2 Score", min_value=0, max_value=1, step=1)
A3 = st.number_input("A3 Score", min_value=0, max_value=1, step=1)
A4 = st.number_input("A4 Score", min_value=0, max_value=1, step=1)
A5 = st.number_input("A5 Score", min_value=0, max_value=1, step=1)
A6 = st.number_input("A6 Score", min_value=0, max_value=1, step=1)
A7 = st.number_input("A7 Score", min_value=0, max_value=1, step=1)
A8 = st.number_input("A8 Score", min_value=0, max_value=1, step=1)
A9 = st.number_input("A9 Score", min_value=0, max_value=1, step=1)
A10 = st.number_input("A10 Score", min_value=0, max_value=1, step=1)

# Predict button
if st.button("Predict"):

    input_data = np.array([[A1, A2, A3, A4, A5, A6, A7, A8, A9, A10]])

    input_data = scaler.transform(input_data)

    prediction = model.predict(input_data)
    prob = model.predict_proba(input_data)[0][1]

    total_score = sum([A1, A2, A3, A4, A5, A6, A7, A8, A9, A10])

    #  All inside button block
    st.write(f"Total Score: {total_score}/10")

    if total_score >= 7:
        st.warning("High likelihood based on questionnaire")
    elif total_score >= 4:
        st.info("Moderate likelihood")
    else:
        st.success("Low likelihood")

    #  Always show confidence
    st.progress(float(prob))

    #  Prediction output
    if prediction[0] == 1:
        st.error(f"⚠️ Autism Detected ({prob*100:.2f}% risk)")
    else:
        st.success(f"✅ No Autism ({prob*100:.2f}% risk)")

    #  Bonus (very professional)
    st.caption("⚠️ This is a screening tool, not a medical diagnosis.")