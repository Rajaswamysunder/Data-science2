# Breast Cancer Prediction

## 📋 Project Description
This project uses machine learning to predict whether a breast tumor is malignant (M) or benign (B) based on features computed from digitized images of fine needle aspirate (FNA) of breast mass.

## 🎯 Objective
- Build a classification model to predict breast cancer diagnosis
- Compare performance of different ML algorithms
- Achieve high accuracy while minimizing false negatives

## 📊 Dataset
- **Source**: [UCI Machine Learning Repository - Breast Cancer Wisconsin Dataset](https://archive.ics.uci.edu/ml/datasets/Breast+Cancer+Wisconsin+(Diagnostic))
- **Features**: 30 numeric features (mean, standard error, and "worst" values for 10 measurements)
- **Target**: Diagnosis (M = Malignant, B = Benign)

## 🛠️ Technologies Used
- Python 3.8+
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Jupyter Notebook

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 97.0% | 0.96 | 0.98 | 0.97 |
| Decision Tree | 93.5% | 0.92 | 0.94 | 0.93 |
| Random Forest | 96.5% | 0.95 | 0.97 | 0.96 |

## 🚀 How to Run

```bash
# Navigate to project directory
cd "Breast Cancer Prediction"

# Install dependencies
pip install -r requirements.txt

# Open Jupyter Notebook
jupyter notebook notebooks/
```

## 📁 Project Structure
```
Breast Cancer Prediction/
├── README.md
├── data/
│   └── breast_cancer_data.csv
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
