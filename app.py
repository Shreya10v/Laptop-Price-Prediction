
import streamlit as st
import pandas as pd
import numpy as np
import pickle
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="💻",
    layout="centered"
)

# Load model and dataset
BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "pipe.pkl", "rb") as file:
    rf = pickle.load(file)

data = pd.read_csv(BASE_DIR / "traineddata.csv")

def reset_inputs():
    st.session_state["company"] = data['Company'].unique()[0]
    st.session_state["laptop_type"] = data['TypeName'].unique()[0]
    st.session_state["ram"] = 2
    st.session_state["os"] = data['OpSys'].unique()[0]
    st.session_state["weight"] = 1.5
    st.session_state["touchscreen"] = "No"
    st.session_state["ips"] = "No"
    st.session_state["screen_size"] = 15.6
    st.session_state["resolution"] = "1920x1080"
    st.session_state["cpu"] = data['Cpu_name'].unique()[0]
    st.session_state["hybrid"] = 0
    st.session_state["ssd"] = 0
    st.session_state["gpu"] = data['Gpu brand'].unique()[0]

# Header
st.title("Laptop Price Predictor")
st.caption("Find the estimated price of a laptop based on its specifications.")

st.divider()

# Two-column layout
col1, col2 = st.columns(2, gap="large")

# LEFT COLUMN: Laptop Details
with col1:

    st.subheader("Laptop Details")

    company = st.selectbox(
        "Brand",
        data['Company'].unique(),
        key="company"
    )

    laptop_type = st.selectbox(
        "Laptop Type",
        data['TypeName'].unique(),
        key="laptop_type"
    )

    ram = st.selectbox(
        "RAM (in GB)",
        [2, 4, 6, 8, 12, 16, 24, 32, 64],
        key="ram"
    )

    os = st.selectbox(
        "Operating System",
        data['OpSys'].unique(),
        key="os"
    )

    weight = st.number_input(
        "Weight (in kg)",
        min_value=0.1,
        value=1.5,
        step=0.1,
        key="weight"
    )

    touchscreen = st.selectbox(
        "Touchscreen",
        ['No', 'Yes'],
        key="touchscreen"
    )

    ips = st.selectbox(
        "IPS Display",
        ['No', 'Yes'],
        key="ips"
    )


# RIGHT COLUMN: Hardware & Display
with col2:

    st.subheader("Hardware & Display")

    screen_size = st.number_input(
        "Screen Size (in inches)",
        min_value=1.0,
        value=15.6,
        step=0.1,
        key="screen_size"
    )

    resolution = st.selectbox(
        "Screen Resolution",
        [
            '1920x1080',
            '1366x768',
            '1600x900',
            '3840x2160',
            '3200x1800',
            '2880x1800',
            '2560x1600',
            '2560x1440',
            '2304x1440'
        ],
        key="resolution"
    )

    cpu = st.selectbox(
        "Processor",
        data['Cpu_name'].unique(),
        key="cpu"
    )

    hybrid = st.selectbox(
        "SSHD (Hybrid Storage)",
        [0, 508, 1000],
        key="hybrid"
    )

    ssd = st.selectbox(
        "SSD (in GB)",
        [0, 8, 128, 256, 512, 1024],
        key="ssd"
    )

    gpu = st.selectbox(
        "GPU Brand",
        data['Gpu brand'].unique(),
        key="gpu"
    )


st.divider()

# Action buttons
predict_col, reset_col = st.columns([3, 1])

with reset_col:
    st.button(
        "Reset",
        use_container_width=True,
        on_click=reset_inputs
    )

with predict_col:
    predict_clicked = st.button(
        "Predict Laptop Price",
        use_container_width=True
    )

# Prediction
if predict_clicked:

    # Convert Yes/No into numerical values
    touchscreen_value = 1 if touchscreen == 'Yes' else 0
    ips_value = 1 if ips == 'Yes' else 0

    # Calculate PPI
    X_resolution = int(resolution.split('x')[0])
    Y_resolution = int(resolution.split('x')[1])

    ppi = (
        (X_resolution ** 2 + Y_resolution ** 2) ** 0.5
    ) / screen_size

    # Prepare input data
    query = pd.DataFrame(
        [[
            company,
            laptop_type,
            ram,
            os,
            weight,
            touchscreen_value,
            ips_value,
            ppi,
            cpu,
            ssd,
            hybrid,
            gpu
        ]],
        columns=[
            'Company',
            'TypeName',
            'Ram',
            'OpSys',
            'Weight',
            'TouchScreen',
            'IPS',
            'PPI',
            'Cpu_name',
            'SSD',
            'Hybrid',
            'Gpu brand'
        ]
    )

    # Generate prediction
    prediction = int(np.exp(rf.predict(query)[0]))

    # Display result
    st.markdown(
        f"""
        <div style="
            background-color: #f8f9fa;
            border: 1px solid #dedede;
            padding: 28px;
            border-radius: 12px;
            text-align: center;
            margin-top: 18px;
        ">
            <p style="
                color: #666;
                font-size: 15px;
                margin-bottom: 10px;
            ">
                Estimated Laptop Price
            </p>
            <h1 style="
                color: #222;
                font-size: 40px;
                margin: 0;
            ">
                ₹{prediction:,}
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )

# Footer
st.divider()

st.markdown(
    """
    <div style="text-align: center; color: #888; font-size: 13px;">
        Built by <b>Shreya Vishwakarma</b>
        <br>
        <a href="https://github.com/Shreya10v/Laptop-Price-Prediction"
           target="_blank"
           style="color: #666; text-decoration: none;">
            View Source Code on GitHub
        </a>
    </div>
    """,
    unsafe_allow_html=True
)