🤖 AI Career Analyzer

An AI-powered career recommendation tool that analyzes your technical skills and recommends a suitable career path using Machine Learning.

🚀 Features

- 📊 Analyze multiple technical skills
- 🤖 Machine Learning-based career prediction
- 🎯 Personalized career recommendation
- 🐍 Python, Java, SQL and Statistics skill analysis
- 🧠 Machine Learning skill evaluation
- 💻 Simple terminal-based interface

🛠️ Technologies Used

- Python 3.13
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- StandardScaler
- Git & GitHub

📂 Project Structure

AI-Career-Analyzer/
├── data/
│   ├── raw/
│   │   └── career_data.csv
│   └── processed/
├── src/
│   ├── models/
│   │   └── career_model.py
│   ├── main.py
│   └── __init__.py
├── .gitignore
├── README.md
└── requirements.txt

▶️ How to Run

1. Clone the repository

git clone <YOUR-GITHUB-REPOSITORY-URL>
cd AI-Career-Analyzer

2. Create and activate the virtual environment

python3.13 -m venv .venv
source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Run the analyzer

python -m src.main

📈 Example

=== AI CAREER ANALYZER ===

Enter your skill ratings from 1 to 10.

Python: 9
Java: 6
SQL: 8
Statistics: 8
Machine Learning: 9
Communication: 7

==============================

Recommended Career: Data Scientist

🧠 How It Works

The system takes your skill ratings as input, scales the numerical features using "StandardScaler", and uses a "RandomForestClassifier" to predict the career category that best matches your skills.

🔮 Future Improvements

- Web-based user interface
- More career categories
- Larger training dataset
- Career salary information
- Skill improvement recommendations
- Interactive charts and dashboards
- AI-powered career advice

👨‍💻 Author

Md Afzal

B.Tech Computer Science Engineering

---

⭐ If you find this project useful, consider giving it a star on GitHub!
