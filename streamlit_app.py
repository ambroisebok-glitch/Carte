from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Carte d'enquête", layout="wide")

# Réduit les marges pour laisser plus de place à la carte
st.markdown(
    "<style>.block-container{padding-top:1rem;padding-bottom:0}</style>",
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
html = html_path.read_text(encoding="utf-8")

components.html(html, height=1750, scrolling=True)
