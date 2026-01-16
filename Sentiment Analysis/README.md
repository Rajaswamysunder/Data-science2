# Sentiment Analysis

## 📋 Project Description
This project performs sentiment analysis on text data (reviews, tweets, etc.) to classify them as positive, negative, or neutral using NLP techniques.

## 🎯 Objective
- Build an NLP model for sentiment classification
- Process and analyze text data
- Compare traditional ML vs deep learning approaches

## 📊 Dataset
- **Source**: Product reviews / Twitter data / Movie reviews
- **Features**: Raw text data
- **Target**: Sentiment (Positive/Negative/Neutral)

## 🛠️ Technologies Used
- Python 3.8+
- Pandas, NumPy
- NLTK, TextBlob
- Scikit-learn
- TensorFlow/Keras (for deep learning)
- Matplotlib, WordCloud
- Jupyter Notebook

## 📈 Results

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Naive Bayes | 82.0% | 0.80 | 0.82 | 0.81 |
| Logistic Regression | 85.0% | 0.84 | 0.85 | 0.84 |
| LSTM | 88.0% | 0.87 | 0.88 | 0.87 |

## 🚀 How to Run

```bash
cd "Sentiment Analysis"
pip install -r requirements.txt
jupyter notebook notebooks/
```

## 📁 Project Structure
```
Sentiment Analysis/
├── README.md
├── data/
│   └── reviews_data.csv
├── notebooks/
│   ├── 01_Text_Preprocessing.ipynb
│   ├── 02_EDA_WordCloud.ipynb
│   └── 03_Model_Training.ipynb
├── models/
│   └── sentiment_model.pkl
└── requirements.txt
```

## 👨‍💻 Author
**Rajaswamy** - [GitHub](https://github.com/Rajaswamysunder)

## 📜 License
This project is licensed under the MIT License.
