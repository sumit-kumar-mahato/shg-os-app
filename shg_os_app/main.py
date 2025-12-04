import streamlit as st

st.set_page_config(
    page_title="SHG OS",
    page_icon="🤝",
    layout="wide"
)

st.title("🚀 Welcome to SHG OS Deployment")

st.write("""
This project contains two applications:

### *1️⃣ Admin OS*
Located in: admin_app/

### *2️⃣ User OS*
Located in: user_app/

Use the sidebar to navigate to each module.
""")

st.sidebar.title("Navigation")
choice = st.sidebar.radio("Go to", ["Home", "Admin OS", "User OS"])

if choice == "Admin OS":
    st.switch_page("admin_app/Home.py")

elif choice == "User OS":
    st.switch_page("user_app/home.py")

else:
    st.success("Select a module from the sidebar to begin!")