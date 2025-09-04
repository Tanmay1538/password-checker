import streamlit as st
import re

# Function to calculate password strength score
def password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    return score

# Streamlit UI setup
st.set_page_config(page_title="Password Strength Checker", page_icon="🔐", layout="centered")

st.title("🔐 Password Strength Meter (with Show/Hide)")
st.write("Type your password and check its strength in real-time.")

# 👁 Show/Hide toggle
show_pass = st.checkbox("👁 Show password")

# Input field (toggle between text/password type)
password = st.text_input("Enter your password:", type="default" if show_pass else "password")

if password != "":
    score = password_strength(password)

    # Strength labels + colors
    if score <= 2:
        status = "❌ Weak Password"
        color = "red"
    elif score in [3, 4]:
        status = "⚠️ Medium Password"
        color = "orange"
    else:
        status = "✅ Strong Password"
        color = "green"

    # Custom colorful progress bar
    progress_percentage = int((score / 5) * 100)
    st.markdown(
        f"""
        <div style="width: 100%; background-color: #ddd; border-radius: 10px; margin: 10px 0;">
            <div style="width: {progress_percentage}%; 
                        background-color: {color}; 
                        height: 25px; 
                        border-radius: 10px;">
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Status text
    st.markdown(f"### {status}")

    # Tips
    st.markdown("### 📌 Password Requirements")
    st.write("- At least **8 characters**")
    st.write("- At least **1 lowercase letter**")
    st.write("- At least **1 uppercase letter**")
    st.write("- At least **1 digit**")
    st.write("- At least **1 special character** (!@#$%^&* etc.)")
else:
    st.info("👆 Start typing above to check your password strength.")
