# AI-Powered Smart Mock Interview Preparation Platform

An AI-powered web application that helps candidates prepare for interviews through automatically generated questions, answer evaluation, personalized feedback, and downloadable performance reports.

## Features

- **Custom Interview Setup:** Select an interview domain, job role, experience level, difficulty, and number of questions.
- **AI Question Generation:** Generate relevant interview questions using an LLM through the Groq API.
- **Answer Evaluation:** Evaluate submitted answers based on relevance, conceptual understanding, technical accuracy, clarity, and completeness.
- **Personalized Feedback:** Receive scores, strengths, areas for improvement, and suggested answers.
- **Performance Analysis:** View total score, average score, percentage, and overall performance.
- **PDF Reports:** Download a detailed interview performance report.
- **Reset Interview:** Clear the current interview and start a new session.

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** GPT-OSS 120B
- **LLM API:** Groq API
- **Environment Variables:** python-dotenv
- **PDF Generation:** ReportLab

## Project Structure

```text
AI-Powered-Smart-Mock-Interview-Preparation-Platform/
│
├── app.py
├── groq_client.py
├── question_generator.py
├── answer_evaluator.py
├── pdf_report.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── venv/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd AI-Powered-Smart-Mock-Interview-Preparation-Platform
```

### 3. Create and activate a virtual environment

```bash
python -m venv venv
```

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Groq API key

Create a `.env` file in the project root directory and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own Groq API key. Never upload your actual API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## How It Works

1. Select the interview domain and job role.
2. Choose experience level, difficulty, and number of questions.
3. Generate interview questions using the Groq API.
4. Submit answers to the generated questions.
5. Receive AI-based evaluation and personalized feedback.
6. Review overall performance.
7. Download the interview report as a PDF.

## Future Improvements

- Add user authentication and interview history.
- Support multiple LLM models.
- Add voice-based interview practice.
- Include a progress dashboard to track improvement over time.

## Author

**Udit Rai**

B.Tech – Artificial Intelligence and Machine Learning