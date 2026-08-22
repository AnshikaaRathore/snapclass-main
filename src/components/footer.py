import streamlit as st


def footer_home():
    st.markdown("""
        <div style="
            margin-top: 2rem;
            display: flex;
            justify-content: center;
            align-items: center;
        ">
            <p style="font-weight: bold; color: white;">
                © 2026 SnapClass
            </p>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="
            margin-top: 2rem;
            display: flex;
            justify-content: center;
            align-items: center;
        ">
            <p style="font-weight: bold; color: black;">
                © 2026 SnapClass
            </p>
        </div>
    """, unsafe_allow_html=True)
