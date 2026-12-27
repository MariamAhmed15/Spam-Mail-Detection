# Spam Email Detection

An end-to-end Machine Learning project that classifies an email or SMS message as **Spam** or **Ham** (legitimate).

## Project Overview

This project uses TF-IDF text features and a supervised classification model to identify unwanted messages. It includes a complete Jupyter Notebook for analysis and training, exported model files, and a Streamlit interface for interactive predictions.

## Problem Statement

Spam messages can waste time, promote scams, and encourage unsafe actions. The goal is to classify text automatically so suspicious messages can be identified before a user reads or acts on them.

## Objectives

- Load and validate a public labeled dataset.
- Explore class balance, missing values, duplicates, and message lengths.
- Clean text using a shared preprocessing function.
- Convert text to TF-IDF features.
- Compare Multinomial Naive Bayes with Logistic Regression.
- Select the model using spam F1-score, precision, and recall.
- Export the fitted model and vectorizer.
- Provide a simple Streamlit prediction interface.

## Dataset

The project uses the **UCI SMS Spam Collection**:

- Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- License: Creative Commons Attribution 4.0
- Raw file used by the project: `data/SMSSpamCollection`
- Columns: `label` and `message`
- Labels: `ham` for legitimate messages and `spam` for unwanted messages

The downloaded raw file contains **5,572 records**. The notebook verifies the following actual dataset statistics:

- Missing values: 0
- Duplicate message records: 403
- Ham messages: 4,825
- Spam messages: 747
- Rows after duplicate removal: 5,169
- Rows after empty-text removal: 5,167

The dataset contains SMS messages, so predictions for very different email formats should be treated as experimental.

## Technologies

- Python 3.11
- Jupyter Notebook
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Logistic Regression
- Joblib
- Streamlit
- Git and GitHub

## Machine Learning Methodology

1. Load the tab-separated UCI file.
2. Check missing values, duplicates, class distribution, and message lengths.
3. Fill missing text safely and remove duplicate messages.
4. Convert text to lowercase, replace URLs with `url`, remove punctuation, and normalize whitespace.
5. Create unigram and bigram TF-IDF features.
6. Split the data with an 80/20 train-test ratio and stratification.
7. Fit the TF-IDF vectorizer only on training data.
8. Train Multinomial Naive Bayes and Logistic Regression.
9. Compare accuracy, precision, recall, F1-score, classification reports, and confusion matrices.
10. Select the model with the highest spam F1-score.
11. Export the selected model and vectorizer separately.

## Actual Model Evaluation Results

The test set contains 1,034 messages: 903 ham and 131 spam.

| Model | Accuracy | Spam Precision | Spam Recall | Spam F1 |
|---|---:|---:|---:|---:|
| Multinomial Naive Bayes | 0.9681 | 1.0000 | 0.7481 | 0.8559 |
| Logistic Regression | 0.9662 | 1.0000 | 0.7328 | 0.8458 |

**Selected model:** Multinomial Naive Bayes

It was selected because it achieved the highest spam F1-score. It also had perfect spam precision, meaning no spam prediction in the test set was a false positive.

### Confusion Matrix for the Selected Model

```text
Actual \ Predicted    Ham    Spam
Ham                   903      0
Spam                   33     98
```

- True negatives: 903
- False positives: 0
- False negatives: 33
- True positives: 98

For this project, a false positive hides a legitimate message, while a false negative allows spam to reach the user. The selected model avoids false positives on the test set but still misses 33 spam messages.

## Project Structure

```text
spam-email-detection/
├── app.py
├── Spam_Email_Detection.ipynb
├── text_preprocessing.py
├── data/
│   └── SMSSpamCollection
├── model/
│   ├── spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
├── requirements.txt
├── README.md
├── CONTRIBUTIONS.md
└── .gitignore
```

## Installation on Windows

Open **PowerShell** in the project folder.

```powershell
py -3.11 -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Download the Dataset

The notebook expects `data\SMSSpamCollection`.

```powershell
New-Item -ItemType Directory -Force data | Out-Null
curl.exe -L "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip" -o "data\sms-spam.zip"
Expand-Archive -LiteralPath "data\sms-spam.zip" -DestinationPath "data" -Force
```

## Run the Jupyter Notebook

```powershell
python -m jupyter notebook
```

Open `Spam_Email_Detection.ipynb` and run all cells. Running all cells retrains the models and recreates the files in `model\`.

## Run the Streamlit Application

```powershell
streamlit run app.py
```

Open the local URL shown by Streamlit, paste a message, and select **Predict**.

## Streamlit Community Cloud

The project includes `runtime.txt` so Streamlit Cloud uses Python 3.11. This
matches the tested environment and prevents incompatible wheel builds.

When deploying:

1. Push the latest `requirements.txt`, `runtime.txt`, `app.py`,
   `text_preprocessing.py`, and `model/` files to the GitHub repository.
2. In Streamlit Cloud, select `app.py` as the main file.
3. Reboot the app after the repository is updated.

If Streamlit Cloud reports `ModuleNotFoundError`, verify that
`requirements.txt` is in the repository root and contains `joblib==1.4.2`.
The app cannot import `joblib` unless dependency installation completes.

## Screenshots

Add screenshots of the Streamlit interface and notebook results to a `screenshots` folder, then link them here.

```text
screenshots/
├── streamlit-app.png
└── notebook-results.png
```

## Future Improvements

- Add cross-validation and hyperparameter tuning.
- Compare additional models only when they provide a clear benefit.
- Add stronger tests for preprocessing and application behavior.
- Add an email-specific dataset for email rather than SMS classification.
- Add explainable predictions showing influential words.
- Deploy the application to a public Streamlit host.

## Git and GitHub

Initialize and commit the project:

```powershell
git init
git add .
git commit -m "Complete spam email detection project" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
git branch -M main
```

Create a public repository named `spam-email-detection` on GitHub, then connect it:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/spam-email-detection.git
git push -u origin main
```
