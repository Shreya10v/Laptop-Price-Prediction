import streamlit as st
import pandas as pd
import numpy as np
import pickle

file1 = open('pipe.pkl', 'rb')
rf = pickle.load(file1)
file1.close()

# Apple,Ultrabook,8,Mac,1.37,0,1,226.98300468106115,Intel Core i5,128,0,Intel

data = pd.read_csv("traineddata.csv")

data['IPS'].unique()

st.title("Laptop Price Predictor")

company = st.selectbox('Brand', data['Company'].unique())



# type of laptop

type = st.selectbox('Type', data['TypeName'].unique())

# Ram present in laptop

ram = st.selectbox('Ram(in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64])

# os of laptop

os = st.selectbox('OS', data['OpSys'].unique())

# weight of laptop

weight = st.number_input('Weight of the laptop')

# touchscreen available in laptop or not

touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])

# IPS

ips = st.selectbox('IPS', ['No', 'Yes'])

# screen size

screen_size = st.number_input(
    'Screen Size (in inches)',
    min_value=1.0,
    value=15.6,
    step=0.1
)

# resolution of laptop

resolution = st.selectbox('Screen Resolution', [
                          '1920x1080', '1366x768', '1600x900', '3840x2160', '3200x1800', '2880x1800', '2560x1600', '2560x1440', '2304x1440'])

# cpu

cpu = st.selectbox('CPU', data['Cpu_name'].unique())

# Hybrid Storage

hybrid = st.selectbox('SSHD (Hybrid Storage)', [0, 508, 1000])

# ssd

ssd = st.selectbox('SSD(in GB)', [0, 8, 128, 256, 512, 1024])

gpu = st.selectbox('GPU(in GB)', data['Gpu brand'].unique())


if st.button('Predict Price'):

    # Step 1: Validate inputs
    if screen_size <= 0:
        st.error("Please enter a valid screen size.")
    
    elif weight <= 0:
        st.error("Please enter a valid laptop weight.")

    else:
        # Step 2: Convert Yes/No into numerical values
        touchscreen_value = 1 if touchscreen == 'Yes' else 0
        ips_value = 1 if ips == 'Yes' else 0

        # Step 3: Calculate PPI
        X_resolution = int(resolution.split('x')[0])
        Y_resolution = int(resolution.split('x')[1])

        ppi = ((X_resolution**2) + (Y_resolution**2))**0.5 / screen_size

        # Step 4: Prepare input data
        query = pd.DataFrame(
            [[company, type, ram, os, weight,
              touchscreen_value, ips_value, ppi,
              cpu, ssd, hybrid, gpu]],
            columns=[
                'Company', 'TypeName', 'Ram', 'OpSys',
                'Weight', 'TouchScreen', 'IPS', 'PPI',
                'Cpu_name', 'SSD', 'Hybrid', 'Gpu brand'
            ]
        )

        # Step 5: Predict price
        prediction = int(np.exp(rf.predict(query)[0]))

        # Step 6: Display result
        st.success(f"Estimated laptop price: ₹{prediction:,}")

