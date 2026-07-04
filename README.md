# 🏠 Work-from-Home Employee Burnout Prediction

This project predicts the **burnout risk level** (**Low**, **Medium**, **High**) of employees working from home based on their daily work patterns and wellness metrics. The goal is to help organizations identify employees at risk of burnout early and enable timely interventions.

---

# 📌 Dataset

The dataset contains approximately **1,800 employee daily records** with the following features:

| Column | Description |
|---------|-------------|
| `user_id` | Unique employee identifier |
| `day_type` | Weekday / Weekend |
| `work_hours` | Total hours worked |
| `screen_time_hours` | Hours spent in front of a screen |
| `meetings_count` | Number of meetings attended |
| `breaks_taken` | Number of breaks taken |
| `after_hours_work` | Whether employee worked after office hours (0/1) |
| `sleep_hours` | Hours of sleep the previous night |
| `task_completion_rate` | Percentage of assigned tasks completed |
| `burnout_score` | Continuous burnout indicator *(excluded during model training to avoid data leakage)* |
| **`burnout_risk`** | **Target Variable:** Low, Medium, High |

---

# 📂 Project Structure

```text
ML_Project/
│
├── data/
│   ├── dataset.csv                 # Raw dataset
│   └── cleaned_data.csv            # Preprocessed dataset
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb      # Data Cleaning & Preprocessing
│   ├── 02_eda.ipynb                # Exploratory Data Analysis
│   └── 03_model_building.ipynb     # Model Training & Evaluation
│
├── model/
│   ├── model.pkl                   # Trained Random Forest Model
│   ├── scaler.pkl                  # StandardScaler
│   └── label_encoder.pkl           # Label Encoder
│
├── app.py                          # Streamlit Web Application
├── requirements.txt                # Project Dependencies
├── README.md                       # Documentation
└── .gitignore                      # Git Ignore File
```

---

# 🚀 How to Run the Project

## 1️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd ML_Project
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run the Jupyter Notebooks (In Order)

### **01_data_cleaning.ipynb**

- Handles missing values
- Encodes categorical features
- Scales numerical features
- Saves:
  - `cleaned_data.csv`
  - `scaler.pkl`
  - `label_encoder.pkl`

---

### **02_eda.ipynb**

Performs Exploratory Data Analysis including:

- Distribution plots
- Correlation heatmap
- Burnout risk visualization
- Feature relationships
- Boxplots
- Count plots

---

### **03_model_building.ipynb**

- Feature selection
- Train-Test Split
- Model Training
- Hyperparameter Tuning
- Model Evaluation
- Saves:

```text
model.pkl
```

---

## 4️⃣ Launch the Streamlit App

```bash
streamlit run app.py
```

The application will automatically open in your browser.

Simply:

- Enter employee details using the sidebar
- Click **Predict Burnout Risk**
- View the predicted burnout category instantly

---

# 🤖 Machine Learning Workflow

```
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Encoding
      │
      ▼
Feature Scaling
      │
      ▼
EDA
      │
      ▼
Model Training
      │
      ▼
Hyperparameter Tuning
      │
      ▼
Model Evaluation
      │
      ▼
Save Model
      │
      ▼
Deploy with Streamlit
```

---

# 📈 Model Performance

The tuned **Random Forest Classifier** achieved the following performance on the test dataset:

| Metric | Score |
|---------|-------|
| Accuracy | **~90%** |
| Precision (Macro Avg) | **0.89** |
| Recall (Macro Avg) | **0.88** |
| F1 Score (Macro Avg) | **0.88** |

### Highlights

- Excellent overall classification accuracy
- High recall for **High Burnout Risk** employees
- Balanced performance across all three classes

---

# 📊 Exploratory Data Analysis (EDA) Insights

### 😴 Sleep Hours

- Strongest negative relationship with burnout
- Less sleep significantly increases burnout risk

---

### 💻 Screen Time

- Higher screen time increases burnout probability

---

### ⏰ Work Hours

- Longer working hours are associated with higher burnout

---

### ☕ Breaks Taken

- Employees taking more breaks generally experience lower burnout

---

### 📅 Day Type

- Burnout levels tend to be higher on weekdays than weekends due to heavier workloads

---

# 💼 Business Impact

This solution can help HR departments by:

- Identifying employees at risk before burnout becomes severe
- Supporting data-driven wellness initiatives
- Encouraging healthier work habits
- Reducing employee turnover
- Improving productivity and job satisfaction

Managers can also simulate different scenarios, such as:

- Increasing sleep hours
- Reducing work hours
- Increasing breaks
- Limiting screen time

to understand how these changes influence burnout risk.

---

# 🔮 Future Improvements

- Add **SHAP Explainability** for prediction transparency
- Build a REST API using Flask or FastAPI
- Real-time monitoring dashboard
- Historical burnout trend analysis
- Employee sentiment analysis integration
- Team-level burnout prediction
- Power BI / Tableau dashboard integration
- Cloud deployment (AWS, Azure, Render)

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Computing |
| Scikit-learn | Machine Learning |
| XGBoost | Model Comparison |
| Matplotlib | Visualization |
| Seaborn | Statistical Visualization |
| Streamlit | Web Application |
| Pickle | Model Serialization |
| Jupyter Notebook | Development Environment |

---

# 📸 Application Features

✅ Professional Streamlit Interface

✅ Real-time Prediction

✅ User-friendly Input Controls

✅ Clean Dashboard

✅ Fast Prediction

✅ Machine Learning Powered

---

# 📌 Project Pipeline

```
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
Encoding
   │
   ▼
Scaling
   │
   ▼
EDA
   │
   ▼
Feature Selection
   │
   ▼
Model Training
   │
   ▼
Hyperparameter Tuning
   │
   ▼
Evaluation
   │
   ▼
Model Saving
   │
   ▼
Streamlit Deployment
```

---

# 📄 License

This project is created for **educational and demonstration purposes**.

You are free to modify and use it for learning, research, and portfolio development.

---

# 👨‍💻 Author

**Sahil Pednekar**

If you found this project useful, feel free to ⭐ the repository.

---

# 📧 Contact

For questions, suggestions, or collaboration, please connect via **GitHub** or **Email**.

**Email:** sahilpednekar61@gmail.com

---

## ⭐ If you like this project, don't forget to star the repository!