# Bank Marketing Campaign Analysis & Subscription Prediction

## Project Overview

This project aims to analyze bank marketing campaign data and predict whether a customer is likely to subscribe to 
a term deposit product

The project follows an end-to-end Data Analytics and Machine Learning workflow, including:

* Exploratory Data Analysis (EDA) 
* Data Cleaning 
* Feature Engineering 
* Business Data Analysis
* SQL Database Management
* Machine Learning Modeling
* Model Evaluation
* Power BI Dashboard
* Web Prediction System

---

## Business Objective 
The objective of this project is to help marketing teams identify potential customers who are more 
likely to subscribe to a term deposit product, enabling more efficient campaign targeting 
and improving conversion rates. 

---

# Project Architecture 

Raw Dataset (Kaggle)
↓
Data Understanding
↓
Exploratory Data Analysis (EDA)
↓
Feature Engineering
↓
SQL Database Storage
↓
Machine Learning Pipeline
↓
Model Evaluation
↓
Prediction System
↓
Power BI Dashboard

---

# Project Structure 

bank-marketing-campaign-analysis/ 
│
├── analysis/
├── data/ 
├── evaluation/ 
├── explore_data/ 
├── powerbi/
├── random_forest/
├── reports/ 
├── results/ 
├── saved_models/ 
├── screenshots/ 
├── sql/ 
├── web_app/ 
├── README.md 
├── requirements.txt

---

# Dataset

Source:

Bank Marketing Dataset (Kaggle)

Dataset includes:

* Demographic Information
* Campaign Information
* Loan Information
* Economic Indicators
* Subscription Outcome

Target Variable:

y

* yes = Customer subscribed
* no = Customer did not subscirbed

---

# Exploratory Data Analysis

Key activities:

* Data type inspection
* Missing value analysis
* Distribution analysis
* Target variable analysis
* Class imbalance analysis 

Key finding:

The dataset is highly imbalanced, with significantly more non-subscribed customers
than subscribed customers.

---

# Feature Engineering

New features created:

* age_group
* customer_type
* contacted_before
* total_contacts
* long_call_flag
* loan_status

Objectives:

* Improve model learning capability
* Enhance predictive performance
* Incorporate business - oriented insights

---

# Business Data Analysis

Performed analysis in the following areas:  
1. Customer Analysis 
2. Aampaign Analysis 
3. Loan Analysis 
4. Economic Analysis 
5. Business Metrics 

# SQL Workflow

SQL Server was used for data storage and analysis. 

Process: 
1. Database Connection 
2. Database Creation
3. Staging Table Creation
4. CSV Data Loading
5. Production Table Creation
6. Data Insertion 
7. SQL Analysis Queries 

Example SQL analyses:

* Conversion rate follow job
* Conversion theo age_group 
* Campaign Duration Impact
* Loan Impact Analysis 
* Best Performing Months

---

# Machine Learning

Algorithm:

Random Forest Classifier

Pipeline:

Feature Engineering
→ One-Hot Encoding
→ Random Forest

Training Strategy:

* Train Set
* Validation Set
* Multiple Random Seeds
* Best Model Selection

Model Output:

* best_model.pkl
* columns.pkl

---

# Model Evaluation

Metrics:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC AUC 
* Log Loss
* Confusion Matrix

Visualization:

* Accuracy Comparison
* F1 Comparison
* Confusion Matrix
* Training Curves

---

# Prediction System

A web-based prediction system was developed to predict new customer subscriptions

Output:

* Prediction results
* Probability score 
* Opportunity Level
* Top influencing factors 
* Customer Summary
* Recommendation

---

# Power BI Dashboard

The dashboard consists of:

### Executive Overview

High-level campaign performance overview.

### Customer Analysis

Customer segmentation and demographic insights.

### Campaign Analysis

Campaign effectiveness and conversion performance.

Key KPIs:

* Total Customers
* Subscription Rate
* Campaign Success Rate
* Customer Segmentation

---

# Technologies Used

* Python
* Jupyter Notebook
* Pandas
* NumPy
* Scikit-Learn
* SQL Server
* Power BI
* Joblib

---

# Project Results

The project successfully combines data analytics, machine learning, SQL, and business intelligence tools into a unified solution for marketing campaign optimization.

The predictive model helps identify potential subscribers while the Power BI dashboard provides actionable business insights for decision-making.

--- 

# Conclusion
This project delivers a comprehensive data-driven solution for analyzing marketing campaigns and predicting customer subscription behavior, helping financial institutions improve targeting efficiency and increase conversion rates.

--- 
# Important Note

When using the prediction system, please ensure that the "contact" field only uses one of the following values from the original dataset:

* cellular
* telephone

--- 
# Author 

Le Phuong Truc 
Data Analytics | SQL | Power BI | Machine Learning 

LinkedIn: linkedin.com/in/trúc-lê-8a8102361
GitHub: https://github.com/LePhuongTruc13 
Email: lptruc1310@gmail.com

