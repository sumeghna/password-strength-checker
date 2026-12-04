import streamlit as st
from checker import rate_password, get_feedback

st.title("Password Strength Checker")
st.write("Type a password to see how strong it is. Nothing you type is saved.")

password = st.text_input("Password", type="password")

if password:
    rating = rate_password(password)
    st.subheader(f"Strength: {rating}")

    tips = get_feedback(password)
    if tips:
        st.write("How to improve:")
        for tip in tips:
            st.write("- " + tip)
    else:
        st.success("Looks good. Keep it unique and don't reuse it anywhere else.")