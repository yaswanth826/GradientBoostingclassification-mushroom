# Mushroom Classification - Simple Input/Output App
import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Mushroom Classifier", page_icon="🍄")

st.title("🍄 Mushroom Classification")

import os
import pickle
import streamlit as st

@st.cache_resource
def load_model():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(BASE_DIR, "mushroom_model.pkl")

    with open(model_path, "rb") as f:
        return pickle.load(f)
# Input features
st.header("Input Features")

col1, col2 = st.columns(2)

with col1:
    cap_diameter = st.number_input("Cap Diameter (mm)", min_value=1.0, max_value=5000.0, value=1000.0)
    cap_shape = st.selectbox("Cap Shape", options=[(0, "Bell"), (1, "Conical"), (2, "Convex"), (3, "Flat"), (4, "Raised"), (5, "Unknown")], format_func=lambda x: x[1])
    gill_attachment = st.selectbox("Gill Attachment", options=[(0, "Adnate"), (1, "Adnexed"), (2, "Decurrent"), (3, "Free"), (4, "Notched"), (5, "Unknown")], format_func=lambda x: x[1])
    gill_color = st.selectbox("Gill Color", options=[(0, "Brown"), (1, "Buff"), (2, "Chocolate"), (3, "Cinnamon"), (4, "Gray"), (5, "Green"), (6, "Olive"), (7, "Orange"), (8, "Pink"), (9, "Purple"), (10, "Red"), (11, "White"), (12, "Yellow"), (13, "Unknown")], format_func=lambda x: x[1])

with col2:
    stem_height = st.number_input("Stem Height (cm)", min_value=0.0, max_value=50.0, value=5.0)
    stem_width = st.number_input("Stem Width (mm)", min_value=1.0, max_value=5000.0, value=1000.0)
    stem_color = st.selectbox("Stem Color", options=[(0, "Brown"), (1, "Buff"), (2, "Chocolate"), (3, "Cinnamon"), (4, "Gray"), (5, "Green"), (6, "Olive"), (7, "Orange"), (8, "Pink"), (9, "Purple"), (10, "Red"), (11, "White"), (12, "Yellow"), (13, "Unknown")], format_func=lambda x: x[1])
    season = st.selectbox("Season", options=[(0, "Spring"), (1, "Summer"), (2, "Autumn"), (3, "Winter")], format_func=lambda x: x[1])

# Create features
features = pd.DataFrame({
    'cap_diameter': [cap_diameter],
    'cap_shape': [cap_shape[0]],
    'gill_attachment': [gill_attachment[0]],
    'gill_color': [gill_color[0]],
    'stem_height': [stem_height],
    'stem_width': [stem_width],
    'stem_color': [stem_color[0]],
    'season': [season[0]]
})

# Predict
if st.button("Predict", type="primary", width='stretch'):
    prediction = model.predict(features)[0]
    proba = model.predict_proba(features)[0]
    
    st.divider()
    st.header("Output")
    
    if prediction == 0:
        st.success("🍽️ EDIBLE - Safe to eat!")
    else:
        st.error("☠️ POISONOUS - Do not eat!")
    
    st.write(f"Confidence - Edible: {proba[0]*100:.1f}% | Poisonous: {proba[1]*100:.1f}%")

