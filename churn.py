import pandas as pd
import numpy as np

#Load dataset
df = pd.read_csv('Telco-Customer-churn.csv')

#inspect the dataset
print(f"Dataset Shape: {df.shape}")
df.head()

#DATA CLEANING
# 1. Converting Total charges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
# 2. Check for number of nulls created
print(f"Missing TotalCharges: {df['TotalCharges'].isnull()}")
# 3. Drop rows with null TotalCharges
df.dropna(subset=['TotalCharges'], inplace=True)
# Standardize categorical Labels
df.replace('No internet service', 'No', inplace=True)
df.replace('No phone service', 'No', inplace=True)
# 4. Converting 'SeniorCitizen from 0 and 1 to No and Yes
df['SeniorCitizen'] = df['SeniorCitizen'].map({0: 'No', 1: 'Yes'})
# 5. Drop metadata columns
df.drop(['customerID'], axis=1, inplace=True)
#save Clean dataset to a new csv file
df.to_csv('Cleaned_Telco_Churn.csv', index=False)

