# House Price Prediction

## 📋 Project Description
This project predicts house prices based on various features such as location, area, number of bedrooms, bathrooms, and other property characteristics using regression techniques.

## 🎯 Objective
- Build a regression model to predict house prices
- Perform feature engineering to improve model accuracy
- Compare different regression algorithms

## 📊 Dataset
- **Features**: Location, Area (sq ft), Bedrooms, Bathrooms, Amenities, etc.
- **Target**: House Price (in USD/INR)

## 🛠️ Technologies Used
- Python 3.8+
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Jupyter Notebook

## 📈 Results

| Model | R² Score | MAE | RMSE |
|-------|----------|-----|------|
| Linear Regression | 0.78 | 45,000 | 62,000 |
| Ridge Regression | 0.80 | 42,000 | 58,000 |
| Random Forest | 0.88 | 32,000 | 45,000 |

## 🚀 How to Run

```bash
cd "House Price Prediction"
pip install -r requirements.txt
jupyter notebook notebooks/
```

## 📁 Project Structure
```
House Price Prediction/
├── README.md
├── data/
│   └── house_data.csv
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
