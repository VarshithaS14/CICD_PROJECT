import streamlit as st
import requests

# Title and instructions
st.title(" Student Pass/Fail Predictor")
st.write("Enter marks for 3 subjects to predict whether the student will pass or fail.")

# Input fields
mark1 = st.number_input(" Maths Marks", min_value=0, max_value=100, value=50)
mark2 = st.number_input(" Science Marks", min_value=0, max_value=100, value=50)
mark3 = st.number_input(" English Marks", min_value=0, max_value=100, value=50)

# Store features in a list
features = [mark1, mark2, mark3]

# Predict Button
if st.button("Predict Result"):
    if all(mark >= 35 for mark in features):
        st.success(" Student has Passed ")
    else:
        st.error(" Student has Failed ")

# Optional: Display average score
avg = sum(features) / 3
st.write(f" Average Marks: {avg:.2f}")