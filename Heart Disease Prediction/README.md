# Heart Disease Prediction

## 📋 Project Description
This project predicts the likelihood of heart disease in patients based on medical attributes using machine learning classification algorithms.

## 🎯 Objective
- Build a classification model to predict heart disease risk
- Identify key factors contributing to heart disease
- Create a model suitable for medical screening

## 📊 Dataset
- **Source**: [UCI Heart Disease Dataset](https://archive.ics.uci.edu/ml/datasets/heart+disease)
- **Features**: Age, Sex, Chest Pain Type, Blood Pressure, Cholesterol, etc.
- **Target**: Presence of Heart Disease (0 = No, 1 = Yes)

## 🛠️ Technologies Used
- Python 3.8+
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Jupyter Notebook

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 85.0% | 0.84 | 0.86 | 0.85 |
| SVM | 87.0% | 0.86 | 0.88 | 0.87 |
| Random Forest | 89.0% | 0.88 | 0.90 | 0.89 |
| KNN | 84.0% | 0.83 | 0.85 | 0.84 |

## 🚀 How to Run

```bash
cd "Heart Disease Prediction"
pip install -r requirements.txt
jupyter notebook notebooks/
```

## 📁 Project Structure
```
Heart Disease Prediction/
├── README.md
├── data/
│   └── heart_data.csv
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Preprocessing.ipynb
│   └── 03_Model_Training.ipynb
├── models/
│   └── best_model.pkl
└── requirements.txt
```

## 👨‍💻 Author
**Rajaswamy** - [GitHub](https://github.com/Rajaswamysunder)

## 📜 License
This project is licensed under the MIT License.
