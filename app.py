import streamlit as st
import database as db
import style

st.set_page_config(page_title="Bill Reader", page_icon="🧾", layout="wide")
db.init()
style.apply()
st.sidebar.markdown("## 🧾 Bill Reader\nSnap it, check it, track it.")
st.navigation([
    st.Page("views/add.py", title="Add bill", icon="📷", default=True),
    st.Page("views/dashboard.py", title="Dashboard", icon="📊"),
    st.Page("views/history.py", title="History", icon="🔎"),
]).run()
