import streamlit as st

st.title("my streamlit app")

st.write("this is my first streamlit app.")

name = st.text_input("Enter your name:")
st.write("welcome", name)

age = st.number_input("Enter your age:", min_value=0, max_value=120)
st.write("Your age is:", age)

marks = st.slider("Enter your marks",0,100)
st.write("Your marks are:", marks)

Course =st.selectbox("Select your course",
                     ["Python","Java","C++","JavaScript"])

if st.button("Submit"):
    st.write("Formsubmitted successfully!")

    
    