# Customer Churn Prediction

## 📋 Project Description
This project predicts customer churn for a telecom/subscription business, helping identify customers likely to leave and enabling proactive retention strategies.

## 🎯 Objective
- Build a classification model to predict customer churn
- Identify key factors leading to customer attrition
- Enable data-driven customer retention strategies

## 📊 Dataset
- **Features**: Customer demographics, services subscribed, account info, usage patterns
- **Target**: Churn (Yes/No)

## 🛠️ Technologies Used
- Python 3.8+
- Pandas, NumPy
- Scikit-learn, XGBoost
- Matplotlib, Seaborn
- Jupyter Notebook

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score | AUC-ROC |
|-------|----------|-----------|--------|----------|---------|
| Logistic Regression | 80.0% | 0.78 | 0.75 | 0.76 | 0.82 |
| Random Forest | 85.0% | 0.83 | 0.80 | 0.81 | 0.87 |
| XGBoost | 87.0% | 0.85 | 0.84 | 0.84 | 0.90 |

## 🚀 How to Run

```bash
cd "Customer Churn Prediction"
pip install -r requirements.txt
jupyter notebook notebooks/
```

## 📁 Project Structure
```
Customer Churn Prediction/
├── README.md
├── data/
│   └── churn_data.csv
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Feature_Engineering.ipynb
│   └── 03_Model_Training.ipynb
├── models/
│   └── best_model.pkl
└── requirements.txt
```

## 👨‍💻 Author
**Rajaswamy** - [GitHub](https://github.com/Rajaswamysunder)

## 📜 License
This project is licensed under the MIT License.
