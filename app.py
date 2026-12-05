import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import io
import sys
from contextlib import redirect_stdout
import logging
from openai import OpenAI
import os
from datetime import datetime
import base64

# Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("InsightForge")

# Page config
st.set_page_config(
    page_title="InsightForge | Self-Correcting Agentic Analyst",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #F8FAFC;
    }
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E293B;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        color: #64748B;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
    .agent-card {
        background: white;
        border-radius: 12px;
        padding: 18px 20px;
        margin: 12px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.06);
        border-left: 5px solid #0D9488;
    }
    .agent-title {
        font-weight: 600;
        color: #1E293B;
        font-size: 1.05rem;
        margin-bottom: 8px;
    }
    .final-answer {
        background: linear-gradient(135deg, #F0FDFA 0%, #ECFDF5 100%);
        border: 1px solid #99F6E4;
        border-radius: 12px;
        padding: 20px;
        margin-top: 16px;
    }
    .stButton > button {
        background-color: #0D9488;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 0.5rem 1.2rem;
    }
    .stButton > button:hover {
        background-color: #0F766E;
    }
    .metric-card {
        background: white;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# ... (full code continues as written in the file - for brevity in this call the complete content is the one from the written app.py)
