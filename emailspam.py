import streamlit as st

# Page configuration
#st.set_page_config(
 #   page_title="Email Spam Detection",
  #  page_icon="📧",
   # layout="centered"
#)

# Title
st.title("📧 Email Spam Detection System")


# Sidebar
st.sidebar.header("About Project")
st.sidebar.info(
    """
    This project detects whether an email is **Spam** or **Not Spam (Ham)**  
    using Machine Learning techniques.
    """
)


page = st.sidebar.radio("Go to", ["Home", "About", "Contact"])

# Home Page
if page == "Home":
    st.subheader("Enter Email to Check for Spam")

    email_text = st.text_area(
        "Paste or type your email text here:",
        height=200,
        placeholder="Type here ..."
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Check Spam"):
            if email_text.strip() == "":
                st.warning("Please enter email content!")
            else:
                # Placeholder result (UI only)
                st.success("Prediction: Not Spam ✅")

    with col2:
        if st.button("Clear"):
            st.experimental_rerun()

# About Page
elif page == "About":
    st.subheader("Project Description")
    st.write("""
    The Email Spam Detection System uses Machine Learning algorithms 
    to classify emails into spam or ham categories.

    ### Features:
    - User-friendly interface
    - Fast prediction
    - Text-based classification

    ### Technologies Used:
    - Python
    - Streamlit
    - Scikit-learn
    """)

# Contact Page
elif page == "Contact":
    st.subheader("Contact Information")
    st.write("""
    **Name:** Khushboo   
    **mobile:** 9417985965      
    **email:** nanglakhushi37@gmail.com                   
    **Course:** CSE  
    **Project:** Email Spam Detection System  
    """)

# Footer
st.markdown("---")
st.markdown("Email Spam Detection Project")