# Spam Message Detector

Classifies English messages as **spam** or **ham** using TF-IDF with Naive Bayes / Logistic Regression, served with Streamlit.

## Demo
Not deployed yet.

## Dataset
[UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

## Run locally
```bash
pip install -r requirements.txt
# Run notebook.ipynb first to create model/spam_model.pkl
streamlit run app.py
```

## Limitations
Trained on English SMS messages, so it may be less accurate on long emails or other languages. It uses message text only.

## Contributions
Solo project: data analysis, preprocessing, modelling, evaluation and the Streamlit app by Fares Abbas
