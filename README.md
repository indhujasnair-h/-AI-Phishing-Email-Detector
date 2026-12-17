\# 🛡️ AI-Powered Phishing Email Detector



An educational cybersecurity project that uses Machine Learning and Natural Language Processing (NLP) to identify potentially phishing emails.



The application analyzes email text and predicts whether an email is \*\*Phishing\*\* or \*\*Legitimate\*\*. It also displays a phishing score and highlights suspicious indicators.



\## 🚀 Features



\- Machine Learning-based email classification.

\- TF-IDF text feature extraction.

\- Multinomial Naive Bayes classifier.

\- Phishing probability score.

\- Rule-based suspicious keyword indicators.

\- Interactive Streamlit web interface.

\- Model evaluation using 5-fold stratified cross-validation.

\- Confusion matrix and classification report.



\## 🧰 Technologies Used



\- Python 3.13

\- Scikit-learn

\- Pandas

\- Streamlit

\- Joblib

\- Natural Language Processing (NLP)



\## 📁 Project Structure



```text

AI\_Phishing\_Email\_Detector/

│

├── app.py

├── train\_model.py

├── requirements.txt

├── README.md

├── .gitignore

│

├── data/

│   └── emails.csv

│

└── models/

&#x20;   └── phishing\_model.joblib  (generated during training)

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Navigate to the project directory



```bash

cd AI\_Phishing\_Email\_Detector

```



\### 3. Create a virtual environment



```bash

python -m venv .venv

```



\### 4. Activate the environment



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### 5. Install dependencies



```bash

pip install -r requirements.txt

```



\### 6. Train the machine learning model



```bash

python train\_model.py

```



This generates the trained model inside the `models` directory.



\### 7. Launch the application



```bash

python -m streamlit run app.py

```



The application will open in your browser.



\## 📊 Model Evaluation



The model was trained using a synthetic dataset containing 102 email samples:



| Category | Samples |

|---|---:|

| Phishing | 51 |

| Legitimate | 51 |

| Total | 102 |



\### 5-Fold Cross-Validation



| Metric | Average Score |

|---|---:|

| Accuracy | 96.0% |

| Precision | 96.2% |

| Recall | 96.1% |

| F1-score | 96.0% |



\### Holdout Evaluation



\- Accuracy: 95%

\- Test samples: 21

\- Correctly classified: 20

\- Incorrectly classified: 1



These are preliminary results from a small synthetic dataset, not evidence of real-world phishing detection accuracy.



\## 🔍 How It Works



1\. The user enters an email subject and body.

2\. The application processes the email text.

3\. TF-IDF converts the text into numerical features.

4\. The trained Naive Bayes model classifies the email.

5\. The application displays the predicted category and phishing score.

6\. Rule-based checks identify suspicious indicators such as urgency, credential requests and payment requests.



\## ⚠️ Limitations



\- The dataset is small and synthetically generated.

\- The model has not been validated against a large, independent real-world email dataset.

\- Similar wording across training and test samples may inflate evaluation scores.

\- Sender reputation, email headers, attachments and domain reputation are not analyzed.

\- The application does not visit or execute suspicious URLs.

\- The phishing score is a model output, not a verified real-world risk probability.



This project is intended for educational and demonstration purposes. It should not replace professional email security solutions or human SOC analyst investigation.



\## 🎯 Future Improvements



\- Expand the dataset using diverse, verified email samples.

\- Evaluate using independent real-world datasets.

\- Add sender and domain reputation analysis.

\- Integrate email header analysis.

\- Explore advanced NLP models.

\- Improve detection of sophisticated phishing campaigns.



\## 👩‍💻 Author



Developed as a beginner-friendly cybersecurity and machine learning portfolio project.



\*\*Focus Areas:\*\* Security Operations Center (SOC), Phishing Detection, Machine Learning and NLP.

