# Vendor Invoice Intelligence System

AI-Driven Freight Cost Prediction & Invoice Risk Flagging.

## 📌 Table of Contents
* [Project Overview](#-project-overview)
* [Tech Stack](#-tech-stack)
* [Project Structure](#-project-structure)
* [Prerequisites & Setup](#-prerequisites--setup)
* [Training Models](#-training-models)
* [Running the Application](#-running-the-application)
* [Author & Contact](#-author--contact)

---

## 📌 Project Overview
This project implements an end-to-end machine learning system designed to support finance teams by:
1. **Predicting expected freight cost** for vendor invoices using regression models.
2. **Flagging high-risk invoices** that require manual review due to abnormal cost, freight, or operational patterns using classification models.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Interface:** Streamlit, Plotly
* **Machine Learning:** Scikit-Learn, Pandas, NumPy, Joblib
* **Database:** SQLite
* **Notebooks:** Jupyter

---

## 📂 Project Structure
```text
Vendor-Invoice-Intelligence-Project/
├── app.py                      # Streamlit web application entry point
├── freight_cost_prediction/    # Data pipelines and training for freight cost forecasting
├── invoice_flagging/           # Data ingestion, risk labeling, and random forest training
├── inference/                  # Prediction modules loading serialized models
├── models/                     # Storage for serialized scikit-learn models and scalers (.pkl)
└── notebooks/                  # Exploratory Jupyter notebooks
```

---

## ⚙️ Prerequisites & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aditishx/Vendor-Invoice-Intelligence-Project.git
   cd Vendor-Invoice-Intelligence-Project
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   Ensure you install required packages such as `streamlit`, `scikit-learn`, `pandas`, `numpy`, `joblib`, and `plotly`.

---

## 🤖 Training Models
You can retrain the machine learning pipelines using the provided training scripts:

* **Train Freight Cost Prediction Model:**
  ```bash
  python freight_cost_prediction/train.py
  ```
* **Train Invoice Risk Flagging Model:**
  ```bash
  python invoice_flagging/train.py
  ```

---

## 🖥️ Running the Application
Launch the interactive Streamlit portal to input invoice details, predict expected freight, and flag risky invoices in real time:

```bash
streamlit run app.py
```

---

## 👤 Author & Contact
Maintained by [aditishx](https://github.com/aditishx).