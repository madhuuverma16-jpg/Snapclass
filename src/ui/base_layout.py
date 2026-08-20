import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(180deg, #5865F2 0%, #4752C4 100%) !important;
        }

        .stApp div[data-testid="stColumn"] {
            background-color: #E0E3FF !important;
            padding: 2.5rem !important;
            border-radius: 2rem !important;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.15) !important;
        }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
        .stApp {
            background: #F7F8FC !important;
        }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        /* Hide Streamlit top bar */
        #MainMenu, footer, header {
            visibility: hidden;
        }

        .block-container {
            padding-top: 1.5rem !important;
        }

        h1 {
            font-family: 'Inter', sans-serif !important;
            font-weight: 800 !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
            color: #1A1A2E !important;
            letter-spacing: -0.02em !important;
        }

        h2 {
            font-family: 'Inter', sans-serif !important;
            font-weight: 700 !important;
            font-size: 2rem !important;
            color: #1A1A2E !important;
        }

        h3, h4, p {
            font-family: 'Inter', sans-serif !important;
            color:#1A1A2E !important;
            font-weight: 400 !important;
        }

        button {
            border-radius: 12px !important;
            background-color: #5865F2 !important;
            color: white !important;
            padding: 10px 22px !important;
            border: none !important;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 14px rgba(88, 101, 242, 0.35) !important;
            transition: all 0.25s ease-in-out !important;
        }

        button[kind="secondary"] {
            border-radius: 12px !important;
            background-color: #EB459E !important;
            color: white !important;
            padding: 10px 22px !important;
            border: none !important;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 14px rgba(235, 69, 158, 0.35) !important;
            transition: all 0.25s ease-in-out !important;
        }

        button[kind="tertiary"] {
            border-radius: 12px !important;
            background-color: #1A1A2E !important;
            color: white !important;
            padding: 10px 22px !important;
            border: none !important;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.2) !important;
            transition: all 0.25s ease-in-out !important;
        }

        button:hover {
            transform: translateY(-2px) scale(1.03) !important;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2) !important;
        }
        </style>
    """, unsafe_allow_html=True)