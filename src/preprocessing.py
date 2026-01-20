import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import LabelEncoder

def load_and_preprocess(path: str | Path) -> pd.DataFrame:
    path = Path(path)

    # 1) Load data (CSV / Excel)
    if path.suffix.lower() == ".csv":
        df = pd.read_csv(path)
    elif path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(path)
    else:
        raise ValueError(f"Unsupported file type: {path.suffix}")

    # 2) Drop duplicates
    df = df.drop_duplicates()

    # 3) Pastikan kolom teks aman untuk operasi .str
    text_cols = [
        "experience_level", "employment_type", "job_title",
        "salary_currency", "employee_residence", "company_location", "company_size"
    ]
    for c in text_cols:
        if c in df.columns:
            df[c] = df[c].astype("string").fillna("Unknown")

    # 4) Buat job_category dari job_title (WAJIB sebelum encoding)
    def map_job_title(df, original_column="job_title", new_column="job_category"):
        job_title_mapping = {
            "data analyst": "Data Analyst",
            "bi analyst": "Data Analyst",
            "analytics": "Data Analyst",
            "data scientist": "Data Scientist",
            "data science": "Data Scientist",
            "decision scientist": "Data Scientist",
            "data engineer": "Data Engineer",
            "etl": "Data Engineer",
            "pipeline": "Data Engineer",
            "machine learning": "ML Engineer",
            "ml": "ML Engineer",
            "deep learning": "ML Engineer",
            "ai": "ML Engineer",
            "data architect": "Data Engineer",
            "big data": "Data Engineer",
            "cloud data": "Data Engineer",
            "data manager": "Data Engineer",
            "head of data": "Data Engineer",
            "director": "Data Engineer",
            "bi developer": "Data Analyst",
            "power bi": "Data Analyst",
            "business intelligence": "Data Analyst",
            "research scientist": "Data Scientist",
            "research engineer": "Data Scientist",
            "statistician": "Data Analyst",
            "quantitative": "Data Analyst",
            "computational biologist": "Data Scientist",
            "robotics": "Data Engineer",
            "nlp": "Data Engineer",
            "applied scientist": "Data Scientist",
            "research analyst": "Data Analyst",
            "data specialist": "Data Scientist",
            "data modeler": "Data Engineer",
        }

        titles = df[original_column].astype("string").fillna("").str.lower()
        df[new_column] = titles.apply(
            lambda title: next((v for k, v in job_title_mapping.items() if k in title), "Other")
        )
        return df

    if "job_title" in df.columns:
        df = map_job_title(df)

    # 5) Mapping singkatan → label (kalau datamu memang masih bentuk EN/MI/FT/CT)
    employment_mapping = {"FT": "Full-Time", "FL": "Freelance", "CT": "Contract", "PT": "Part-Time"}
    experience_mapping = {"EN": "Junior", "MI": "Mid-Level", "SE": "Senior", "EX": "Expert"}

    if "employment_type" in df.columns:
        df["employment_type"] = df["employment_type"].map(employment_mapping).fillna(df["employment_type"])

    if "experience_level" in df.columns:
        df["experience_level"] = df["experience_level"].map(experience_mapping).fillna(df["experience_level"])

    # 6) (Opsional) Encoding untuk model: simpan di kolom baru *_enc (biar EDA/dashboard tetap enak)
    le = LabelEncoder()
    cols_to_encode = [
        "experience_level", "employment_type", "job_title",
        "salary_currency", "employee_residence", "company_location", "company_size"
    ]

    for col in cols_to_encode:
        if col in df.columns:
            df[col + "_enc"] = le.fit_transform(df[col].astype("string"))

    return df
