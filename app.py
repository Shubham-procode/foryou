import streamlit as st
import streamlit.components.v1 as components

# 1. Configuration to hide Streamlit UI elements
st.set_page_config(layout="wide", page_title="For Kairu ❤️")

# 2. CSS Hack to remove margins and make it full screen
st.markdown("""
    <style>
        /* Remove top header */
        header {visibility: hidden;}
        /* Remove footer */
        footer {visibility: hidden;}
        /* Remove default padding */
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }
        /* Make iframe full height */
        iframe {
            height: 100vh !important;
        }
    </style>
""", unsafe_allow_html=True)

# 3. Read the HTML file
# Make sure valentine.html is in the same folder as this app.py
with open("valentine.html", "r", encoding='utf-8') as f:
    html_code = f.read()

# 4. Render the HTML
# height=1000 ensures it takes up the vertical space on mobile/desktop
components.html(html_code, height=1000, scrolling=False)