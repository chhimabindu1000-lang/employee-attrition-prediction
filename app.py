import streamlit as st
import pickle

model = pickle.load(open("employee_attrition_model.pkl", "rb"))
print(model.n_features_in_)

st.title("Employee Attrition Prediction")

age = st.number_input("Age", 18, 60)
monthly_income = st.number_input("Monthly Income", 1000, 100000)
years_at_company = st.number_input("Years at Company", 0, 40)
job_satisfaction = st.slider("Job Satisfaction", 1, 5)
overtime = st.selectbox("Overtime", ["Yes", "No"])

overtime = 1 if overtime == "Yes" else 0

if st.button("Predict"):
    data = [[
        age,
        monthly_income,
        years_at_company,
        job_satisfaction,
        overtime
    ]]

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Employee Likely to Leave")
    else:
        st.success("Employee Likely to Stay")