# India Literacy Dashboard using Machine Learning

Project Title: India Literacy Dashboard using Machine Learning
Developed By: Nikhil Akash Minz
SRN :PES1PG25CA141
Course: MCA

---

# Project Overview

The India Literacy Dashboard is a web-based application developed using Flask, ReactJS, and Machine Learning. The system predicts the literacy category of Indian States and Union Territories based on literacy rate data and provides educational recommendations.

The application uses a Decision Tree Classification model to categorize states into:

* High Literacy
* Medium Literacy
* Low Literacy

The dashboard provides an interactive user interface where users can enter a state name and instantly receive:

* Literacy Rate
* Predicted Category
* AI-generated Educational Suggestions
* Motivational Messages
* Visual Literacy Progress Meter

---

# Objectives

The main objectives of this project are:

1. Analyze literacy data of Indian States and Union Territories.
2. Apply Machine Learning techniques for literacy classification.
3. Provide educational improvement suggestions.
4. Build an interactive dashboard using modern web technologies.
5. Demonstrate the integration of ReactJS, Flask, and Machine Learning.

---

# Technologies Used

## Frontend

* ReactJS
* Axios
* CSS3
* HTML5

## Backend

* Python
* Flask
* Flask-CORS

## Machine Learning

* Scikit-Learn
* Decision Tree Classifier
* Label Encoder

## Data Processing

* Pandas
* NumPy

---

# Dataset

The dataset used in this project contains literacy information for Indian States and Union Territories.

Important dataset column:

Literacy Rate (Persons) - Total - 2011

The dataset file is:

GOI_updated_with_dummy_data.csv

---

# Machine Learning Model

## Algorithm Used

Decision Tree Classifier

The model is trained using literacy rates as the input feature.

### Input Feature

* Literacy Rate (Persons) - Total - 2011

### Output Classes

| Literacy Rate | Category |
| ------------- | -------- |
| Less than 70  | Low      |
| 70 - 84.99    | Medium   |
| 85 and above  | High     |

---

# Working of the Model

### Step 1

Load literacy dataset using Pandas.

### Step 2

Create literacy categories:

* Low
* Medium
* High

### Step 3

Convert categories into numerical values using Label Encoding.

### Step 4

Split dataset into training and testing sets.

### Step 5

Train a Decision Tree Classification model.

### Step 6

Accept state name from user.

### Step 7

Retrieve literacy rate from dataset.

### Step 8

Predict literacy category using trained model.

### Step 9

Display:

* Literacy percentage
* Literacy category
* Educational recommendations
* Motivational messages

---

# Features

## Dashboard Features

* Modern Responsive UI
* AI-based Literacy Prediction
* Literacy Progress Bar
* Dynamic Color Coding
* Recommendation Engine
* Search by State Name
* Error Popup Handling
* Loading Animation

---

# Educational Recommendation Engine

The system contains a recommendation database for:

### Low Literacy States

* Adult literacy programs
* Government schools
* Village learning centers
* Scholarships

### Medium Literacy States

* Digital learning
* STEM education
* Coding education
* Skill development

### High Literacy States

* AI learning
* Research centers
* Entrepreneurship programs
* Startup incubation

---

# API Endpoints

## Get Literacy Information

GET

/literacy/<state_name>

Example:

/literacy/Karnataka

Returns:

* State Name
* Literacy Rate
* Predicted Category
* Suggestions
* Motivational Message

---

## Get All States

GET

/states

Returns:

List of all available states and union territories.

---

# Project Architecture

React Frontend

↓

Axios API Request

↓

Flask Backend

↓

Machine Learning Model

↓

Prediction Result

↓

Dashboard Visualization

---

# Future Enhancements

* Deep Learning Model Integration
* Literacy Trend Analysis
* State Comparison Dashboard
* Data Visualization Charts
* Predict Future Literacy Rates
* Government Scheme Recommendation System

---

# Conclusion

This project demonstrates how Machine Learning can be integrated with modern web technologies to analyze literacy data and provide intelligent educational recommendations. The dashboard offers an easy-to-use interface for understanding literacy levels across Indian States and Union Territories while promoting data-driven educational awareness.

Thank You.
