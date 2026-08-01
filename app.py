from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Multi-LLM Experiment Cost Table",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    header[data-testid="stHeader"], footer { display: none; }
    .stAppViewContainer, .stMain { background: #f5f6f8; }
    .block-container { max-width: 100%; padding: 0 !important; }
    iframe { display: block; width: 100%; border: 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).with_name("multi_llm_experiment_cost_table_en.html")
components.html(html_path.read_text(encoding="utf-8"), height=4200, scrolling=False)
