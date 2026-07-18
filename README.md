# AI Recruitment System

A beginner-friendly, modular Machine Learning application designed to automate candidate screening. This system uses Logistic Regression to analyze candidate profiles and predict their selection status based on experience and core technical competencies.

## 🚀 Features
- **Data-Driven Screening:** Analyzes structured candidate data to determine selection eligibility.

- **Classification Model:** Implements LogisticRegression to handle binary classification (Selected/Rejected).

- **Model Persistence:** Uses pickle to save the trained model, allowing for instant predictions without re-training.

- **Modular Design:** Clearly separated files for data loading, preprocessing, training, and prediction for high maintainability.

- **Interactive CLI:** A user-friendly menu to train the model and test candidates in real-time.

📂 Project Structure
```text
AI_Recruitment_System/
│
├── main.py              # Application entry point and menu logic
├── data_loader.py       # Loads the CSV dataset
├── preprocessing.py     # Splits data into Features (X) and Target (y)
├── model.py             # Logic for training and saving the ML model
├── prediction.py        # Logic to predict candidate outcome using saved model
├── candidates.csv       # Training dataset
├── saved_model.pkl      # Serialized trained model
└── requirements.txt     # Project dependencies