import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime
import time

st.set_page_config(page_title="Smart City Grid", page_icon="🚦", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stMetric { background: #1f2937; padding: 15px; border-radius: 10px; border-top: 4px solid #3b82f6; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏙️ Smart City Lighting Control Center")
st.sidebar.header("Grid Parameters")
unit_cost = st.sidebar.number_input("Cost per kWh (INR)", value=7.5)

if 'savings_log' not in st.session_state:
    st.session_state.savings_log = pd.DataFrame(columns=['Time', 'Power_W', 'Savings_INR'])

placeholder = st.empty()

for _ in range(100):
    lux = np.random.uniform(10, 800)
    power_usage = 100 if lux < 200 else (40 if lux < 500 else 0)
    savings = (100 - power_usage) * (unit_cost / 1000)
    
    new_entry = pd.DataFrame([[datetime.now().strftime('%H:%M:%S'), power_usage, savings]], 
                             columns=st.session_state.savings_log.columns)
    st.session_state.savings_log = pd.concat([st.session_state.savings_log, new_entry]).tail(10)

    with placeholder.container():
        c1, c2, c3 = st.columns(3)
        c1.metric("Grid Load", f"{power_usage}W", delta="-60%" if power_usage < 100 else "Full Load")
        c2.metric("Ambient Light", f"{round(lux)} Lux")
        c3.metric("Accumulated Savings", f"₹{round(st.session_state.savings_log['Savings_INR'].sum(), 4)}")

        fig = px.bar(st.session_state.savings_log, x='Time', y='Power_W', title="Live Grid Power Consumption",
                     color_discrete_sequence=['#3b82f6'])
        st.plotly_chart(fig, use_container_width=True)
    time.sleep(2)
