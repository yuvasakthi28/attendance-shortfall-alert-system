# 📊 Attendance Shortfall Alert System

A Streamlit web application that analyzes student attendance records, calculates exact class shortfalls required to reach the **75% attendance threshold** using Python/Pandas, and drafts supportive alert messages for students, parents, and Heads of Department (HODs) via the **Groq API**.

## 🌐 Live App URL
* https://attendance-shortfall-alert-system-hk3lfsjcepqxw7hiqhyd4x.streamlit.app/

## ✨ Key Features
* **Deterministic Math Engine (Pandas):** Computes attendance percentages, exact additional classes needed (`ceil(3 * held - 4 * attended)`), and recovery status (`Safe`, `Recoverable`, or `Not recoverable`) without relying on LLM math.
* **At-Risk Filtering & CSV Export:** Filters students below 75% attendance and exports a downloadable `at_risk_students.csv` report.
* **AI-Powered Communication (Groq API):** Generates polite, non-threatening student alerts, formal parent notifications, and executive HOD section summaries using exact computed figures.
* **Privacy & Security First:** Uses synthetic student IDs with no personal contact details, processes single records per API call, and secures credentials via `.env` / Streamlit Secrets.

## 📁 Project Structure
```text
attendance-alert-system/
├── data/
│   └── attendance.csv        # Synthetic dataset (87 records)
├── prompts/
│   ├── student_prompt.txt    # Student alert prompt template
│   ├── parent_prompt.txt     # Parent notification prompt template
│   └── hod_prompt.txt        # HOD section summary prompt template
├── tests/
│   └── test_math.py          # Unit tests for shortfall calculations
├── .env.example              # Environment variable template
├── .gitignore                # Excludes .env and cache files
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── test-log.md               # Manual test cases and prompt tuning log
└── README.md                 # Project documentation
```

## 🚀 How to Run Locally
1. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```
2. **Set up your API key:**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```text
   GROQ_API_KEY=your_groq_api_key_here
   ```
3. **Run the Streamlit app:**
   ```bash
   python -m streamlit run app.py
   ```
4. **Run unit tests:**
   ```bash
   python tests/test_math.py
   ```
