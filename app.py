import streamlit as st
st.title("College FAQ Helper")
st.write("Welcome to College FAQ Helper!")
st.subheader("Ask Your Question")
question = st.text_input("Enter your question:")
if st.button("Submit"):
    if "library" in question.lower():
        st.success("Library is open from 9 AM to 5 PM.")
    elif "exam" in question.lower():
        st.success("Exam timetable will be announced by the college.")
    elif "attendance" in question.lower():
        st.success("Students must maintain 75% attendance.")
    elif "bus" in question.lower():
        st.success("Contact the transport office for bus pass details.")
    elif "hostel" in question.lower():
        st.success("Contact the hostel office for accommodation details.")
    else:
        st.warning("Sorry! Answer not available.")