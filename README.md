# Data Science Salaries Dashboard  
(Data Analyst Portfolio)

This project presents an **interactive Data Science Salaries Dashboard** developed as part of a **Data Analyst portfolio**. The dashboard analyzes global salary trends in the data science industry and delivers insights through clear and interactive visualizations to support data-driven decision making.

---

## Project Purpose

The primary objective of this project is to demonstrate practical **Data Analyst competencies**, including:

- Cleaning and preparing real-world datasets  
- Conducting exploratory data analysis (EDA) to extract meaningful insights  
- Translating raw data into relevant business metrics  
- Developing interactive dashboards for stakeholder analysis  

This project focuses on **data analysis and interpretation**, rather than predictive or machine learning modeling.

---

## Business Questions Addressed

The analysis aims to answer the following key questions:

- What are the most common job roles in the data science industry?  
- How do salaries vary across different experience levels?  
- Which job categories offer the highest average salaries?  
- How do employment type and company size influence salary distribution?  
- Which roles are most frequently offered as fully remote positions?  

---

## Project Structure

```
data-science-salary-dashboard/
├── data/
│   └── DataScience_salaries_2024.csv
├── notebooks/
│   ├── 01_raw_data_check.ipynb
│   └── 02_eda_insight.ipynb
├── src/
│   └── preprocessing.py
├── app/
│   └── app.py
├── reports/
│   └── dashboard_preview.png
├── requirements.txt
└── README.md
```

---

## Analytical Workflow

### 1. Raw Data Inspection  
An initial assessment of the dataset was conducted to:
- Understand the data structure  
- Identify missing values and duplicate records  
- Verify column consistency and data types  

### 2. Data Preprocessing  
Implemented in `src/preprocessing.py` to ensure modularity and reusability. The preprocessing steps include:
- Removing duplicate entries  
- Handling missing and inconsistent categorical values  
- Standardizing job titles  
- Grouping job titles into broader job categories  
- Preparing a clean dataset for analysis and visualization  

### 3. Exploratory Data Analysis (EDA)  
EDA was performed using Jupyter Notebooks to generate insights such as:
- Top 10 most frequent job roles  
- Salary distribution by job category  
- Salary comparison across experience levels  
- Analysis of employment type and company size  

### 4. Dashboard Development  
The cleaned dataset was visualized using **Streamlit**, enabling users to interactively explore salary trends and workforce characteristics.

---

## Dashboard Features

### Key Metrics
- Total number of employees  
- Average salary (USD)  

### Interactive Filters
- Work year  
- Company location  

### Visual Insights
- Average salary by job category  
- Top 10 job roles by employee count  
- Salary comparison by experience level  
- Experience level distribution by company size  
- Job categories by employment type  
- Top 5 fully remote job roles  

---

## Tools and Technologies

- **Python**  
- **Pandas** – data cleaning and analysis  
- **Plotly** – interactive data visualization  
- **Streamlit** – dashboard development  
- **Scikit-learn** – categorical encoding  
- **Jupyter Notebook** – exploratory data analysis  

---

## How to Run the Dashboard

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the dashboard
```bash
streamlit run app/app.py
```

---

## Key Takeaways (Data Analyst Perspective)

- Demonstrates the ability to transform raw data into actionable insights  
- Highlights strong proficiency in exploratory data analysis and visualization  
- Shows experience in developing dashboards for non-technical stakeholders  
- Applies clean, modular, and reusable data preprocessing practices  

---

## Author

**Nurainiyah Solehan**  
Computer Systems Student – Universitas Sriwijaya  
Career Interest: Data Analyst / Data Visualization  

---

## Dashboard Preview

A preview of the dashboard is available in the `reports/` directory.

