# streamlit run app.py

import streamlit as st
import pandas as pd
import joblib

with open("Rf_model.joblib","rb")as file:
    model=joblib.load(file)



df=pd.read_csv("cleaned_df.csv")

st.set_page_config(page_icon="🏠",page_title="HOUSEPRICEPREDICTION",layout="wide")
st.header("HOUSE PRICE PREDICTION")
st.image("house_logo.png",width =300)


with st.container(border=True):

    col1,col2=st.columns(2)
    with col1:
        location=st.selectbox("LOCATION : ",options=df["location"].unique())
        sqft=st.number_input("SQ.FT : ",min_value=300,step=50)


    with col2:
        bath=st.selectbox("Number of Bathrooms : ",options=sorted(df["bath"].unique()))
        bhk=st.selectbox("Number of Bedrooms : ",options=sorted(df["bhk"].unique()))

def get_encoded_loc(location):
    for loc,encoded in zip(df["location"],df["encoded_loc"]):
        if location==loc:
            return encoded
        
encode=get_encoded_loc(location)



if st.button("PREDICT"):
    input_data=[[sqft,bath,bhk,encode]]
    prediction=model.predict(input_data)
    prediction=float(f'{prediction[0]:2f}')
    st.subheader(f"PREDICTED PRICE : Rs. {prediction*100000} ")







