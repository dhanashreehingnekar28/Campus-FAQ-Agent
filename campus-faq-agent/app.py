import streamlit as st

st.set_page_config(page_title="Campus FAQ Agent", page_icon="🎓", layout="wide")
st.navigation([
    st.Page("views/student.py", title="Student portal", icon="🎓", default=True),
    st.Page("views/admin.py", title="Admin login", icon="🔒"),
]).run()
