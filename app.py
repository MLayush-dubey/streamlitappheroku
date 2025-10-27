# -*- coding: utf-8 -*-
"""
Created on Sat Oct 25 18:27:15 2025

@author: aaadu
"""

import pickle
import streamlit as st
from streamlit_option_menu import option_menu

#loading the saved models
diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))
heart_model = pickle.load(open('heart_prediction.sav', 'rb'))
parkinson_model = pickle.load(open('parkinson_prediction.sav', 'rb'))


#creating a sidebar to navigate
with st.sidebar:
    
    selected = option_menu("Multiple Disease Prediction",
                           
                           ["Diabetes Prediction", "Heart Disease Prediction", "Parkinson Disease Prediction"],
                           
                           icons = ['activity', 'heart', 'person-wheelchair'],
                           
                           default_index=0)
#default index 0 means the 1st element of the list will be the default initial page
    
#Diabetes Prediction Page
if (selected=="Diabetes Prediction"):
    
    #giving title to the webpage
    st.title("Diabetes Prediction using SVM")
    
    #getting input from user
    col1, col2, col3 = st.columns(3)
    
    with col1:
        Pregnancies = st.text_input("Pregnancies")
    with col2:
        Glucose = st.text_input("Glucose Level")
    with col3:
        Bloodpressure = st.text_input("Blood pressure")
        
    with col1:
        SkinThickness = st.text_input("Skin thickness level")
    with col2:
        Insulin = st.text_input("Insulin Level")
    with col3:
        BMI = st.text_input("Body Mass Index")
    
    with col1:
        PedigreeFunction = st.text_input("Diabetes Pedigree Function")
    with col2:
        Age = st.text_input("Age of Person")
    
    #empty string to store the output
    diab_diagnosis = ''
    
    #creating a button for prediction
    if st.button("Diabetes Test Result"):
        diab_prediction = diabetes_model.predict([[Pregnancies,Glucose, Bloodpressure, SkinThickness, Insulin, BMI, PedigreeFunction, Age]])

    
        if diab_prediction[0]==1:
            diab_diagnosis = "The person is diabetic"
        else:
            diab_diagnosis = "The person is non-diabetic"
        
    st.success(diab_diagnosis)
    
    
if (selected=="Heart Disease Prediction"):
    
    st.title("Heart Disease Prediction using Logistic Regression")
    
    #getting input from user
    column1, column2, column3 = st.columns(3)
    
    with column1:
        Age = st.text_input("Age of Person")
    with column2:
        Sex = st.text_input("Gender of Person")
    with column3:
        cp = st.text_input("Chest Pain Type")
    
    with column1:
        trestbps = st.text_input("trestbps level")
    with column2:
        chol = st.text_input("Cholestrol level")
    with column3:
        fbs = st.text_input("FBS Level")
        
    with column1:
        restecg = st.text_input("ECG Level")
    with column2:
        thalach = st.text_input("Thalach level")
    with column3:
        exang = st.text_input("Exang level")
    
    with column1:
        oldpeak = st.text_input("Old Peak Level")
    with column2:
        slope = st.text_input("Slope level")
    with column2:
        ca = st.text_input("CA level")
    with column3:
        thal = st.text_input("Thal Level")
    
    
    #creating prediction for heart disease
    heart_diag = ''
    
    #creating a button for testing our prediction
    if st.button("Heart Disease Prediction"):
        heart_prediction = heart_model.predict([[Age,Sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
        
        if heart_prediction[0]==0:
            heart_diag = "The person does not have a heart disease"
        else:
            heart_diag = "The person has a heart disease"
            
    st.success(heart_diag)
    
if  (selected=="Parkinson Disease Prediction"):
    
    st.title("Parkisons Prediction using SVM")
    
    
    colu1, colu2, colu3, colu4 = st.columns(4)
    
    with colu1:
        MDVPFo = st.text_input("MDVP: Fo")
    with colu2:
        MDVPFhi = st.text_input('MDVP:Fhi(Hz)')
    with colu3:
        MDVPFlo = st.text_input("MDVP:Flo(Hz)")
    with colu4:
        MDVPJitter = st.text_input("MDVP:Jitter(%)")
        
    with colu1:
        MDVPJitterabs = st.text_input("MDVP:Jitter(Abs)")
    with colu2:
        MDVPRAP = st.text_input("MDVP:RAP")
    with colu3:
        MDVPPPQ = st.text_input("MDVP:PPQ")
    with colu4:
        JitterDDP = st.text_input("Jitter:DDP")
    
    with colu1:
        MDVPShimmer = st.text_input("MDVP:Shimmer")
    with colu2:
        MDVPShimmerdB = st.text_input("MDVP:Shimmer(dB)")
    with colu3:
        ShimmerAPQ3 = st.text_input("Shimmer:APQ3")
    with colu4:
        ShimmerAPQ5 = st.text_input("Shimmer:APQ5")
        
    with colu1:
        MDVPAPQ = st.text_input("MDVP:APQ")
    with colu2:
        ShimmerDDA = st.text_input("Shimmer:DDA")
    with colu3:
        NHR = st.text_input("NHR")
    with colu4:
        HNR = st.text_input("HNR")
        
    with colu1:
        RPDE = st.text_input("RPDE")
    with colu2:
        DFA = st.text_input("DFA")
    with colu3:
        spread1 = st.text_input("spread1")
    with colu4:
        spread2 = st.text_input("spread2")
        
    with colu1:
        D2 = st.text_input("D2")
    with colu2:
        PPE = st.text_input("PPE")
        
        
    #creating an empty string to store the outputs
    parkinson_diag = ''

    #creating a button for testing the output
    if st.button("Parkinsons Test Result"):
        parkinson_prediction = parkinson_model.predict([[MDVPFo,MDVPFhi,MDVPFlo,MDVPJitter,MDVPJitterabs,MDVPRAP,MDVPPPQ,JitterDDP,MDVPShimmer,MDVPShimmerdB,ShimmerAPQ3,ShimmerAPQ5,MDVPAPQ,ShimmerDDA,NHR,HNR,RPDE,DFA,spread1,spread2,D2,PPE]])
            
        if parkinson_prediction[0]==0:
            parkinson_diag = 'The person does not have parkinson\'s disease'
        else:
            parkinson_diag = 'The person has parkinson\'s disease'
            
    st.success(parkinson_diag)