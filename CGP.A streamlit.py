import streamlit as st

# Title
st.title("CGPA Calculator App")

# Subtitle
st.write("Made by Ayesha Arif")
st.write("Roll No: 5")

# GPA Function
def GPA(marks):
    if marks >= 85:
        return 4.0
    elif marks >= 80:
        return 3.7
    elif marks >= 75:
        return 3.3
    elif marks >= 70:
        return 3.0
    elif marks >= 65:
        return 2.7
    elif marks >= 60:
        return 2.3
    elif marks >= 55:
        return 2.0
    else:
        return 0.0

# Input: Number of Subjects
subjects = st.number_input("Enter number of subjects:", min_value=1, step=1)

total_gpa = 0

# Dynamic Inputs for Marks
for i in range(subjects):
    marks = st.number_input(f"Enter marks of subject {i+1}:", min_value=0.0, max_value=100.0)
    total_gpa += GPA(marks)

# Calculate Button
if st.button("Calculate CGPA"):
    cgpa = total_gpa / subjects
    st.success(f"Your CGPA is: {round(cgpa, 2)}")