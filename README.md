# AI-Powered Smart Mock Interview Preparation Platform

An AI-driven interview preparation application that helps candidates practice interviews, evaluate their responses, identify areas for improvement, and track their performance through personalized feedback.

Built using **Python, Streamlit, Groq API, and GPT-OSS 120B**, this platform generates role-specific interview questions, evaluates candidate answers, and creates downloadable PDF performance reports.

---

## Overview

Preparing for interviews requires consistent practice, feedback, and a clear understanding of technical concepts.

This project provides an interactive mock interview environment where candidates can configure interviews based on their preferred domain, job role, experience level, and difficulty.

The application generates relevant questions, evaluates submitted answers, provides personalized suggestions, and produces a downloadable performance report.

## Key Features

- **Custom Interview Configuration:** Select an interview domain, job role, experience level, difficulty, and number of questions.
- **AI-Powered Question Generation:** Generate relevant interview questions using GPT-OSS 120B through the Groq API.
- **Answer Evaluation:** Evaluate responses based on relevance, conceptual understanding, technical accuracy, clarity, and completeness.
- **Personalized Feedback:** Receive scores, strengths, improvement areas, and suggested answers.
- **Performance Analytics:** View individual scores, average score, total score, percentage, and overall performance.
- **PDF Report Generation:** Download a detailed report containing interview details and question-wise evaluation results.
- **Interview Reset:** Clear the current session and start a new mock interview.

## Application Screenshots

### Interview Configuration

![Interview Configuration](Screenshots/Screenshot%202026-12-16%20164120.png)

### Generated Interview Questions

![Generated Interview Questions](Screenshots/Screenshot%202026-12-16%20191930.png)

### Answer Evaluation and Feedback

![Answer Evaluation](Screenshots/Screenshot%202026-12-16%20191948.png)

### Overall Performance Dashboard

![Performance Dashboard](Screenshots/Screenshot%202026-12-16%20192150.png)

## Sample Evaluation Report

The application generates a downloadable PDF report containing interview details, question-wise scores, strengths, improvement suggestions, and personalized feedback.

[**View Sample Interview Performance Report (PDF)**](Screenshots/Interview_Performance_Report.pdf)

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application interface |
| GPT-OSS 120B | Large Language Model for question generation and answer evaluation |
| Groq API | LLM inference and API integration |
| python-dotenv | Environment variable management |
| ReportLab | PDF report generation |
| Git and GitHub | Version control and project hosting |

## System Architecture

```text
                  User
                    |
                    v
           Streamlit Interface
                 app.py
                    |
          +---------+---------+
          |                   |
          v                   v
   Question Generator   Answer Evaluator
          |                   |
          +---------+---------+
                    |
                    v
                 Groq API
                    |
                    v
              GPT-OSS 120B
                    |
                    v
            Generated Responses
                    |
          +---------+---------+
          |                   |
          v                   v
     Interview UI        PDF Generator
                              |
                              v
                     Performance Report
```

## Project Structure

```text
AI-Powered-Smart-Mock-Interview-Platform/
│
├── Screenshots/
│   ├── Screenshot 2026-12-16 164120.png
│   ├── Screenshot 2026-12-16 191930.png
│   ├── Screenshot 2026-12-16 191948.png
│   ├── Screenshot 2026-12-16 192150.png
│   └── Interview_Performance_Report.pdf
│
├── app.py
├── groq_client.py
├── question_generator.py
├── answer_evaluator.py
├── pdf_report.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/mrrai17/AI-Powered-Smart-Mock-Interview-Platform.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Powered-Smart-Mock-Interview-Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your actual API key.

**Security Note:** Never commit your `.env` file or expose your API key publicly.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## Application Workflow

1. Configure the interview by selecting the domain, job role, experience level, difficulty, and number of questions.
2. Generate interview questions using the Groq API.
3. Submit answers to the generated questions.
4. Receive AI-based evaluation and personalized feedback.
5. Review individual scores and overall performance.
6. Download the interview evaluation report as a PDF.

## Learning Outcomes

Through this project, I gained practical experience in:

- Integrating Large Language Models using an external API.
- Designing prompt-based AI workflows.
- Developing interactive applications using Streamlit.
- Structuring Python applications into reusable modules.
- Processing and validating structured AI responses.
- Generating PDF reports using ReportLab.
- Managing API keys using environment variables.
- Using Git and GitHub for version control.

## Future Enhancements

- Voice-based mock interview functionality.
- User authentication and interview history.
- Support for additional LLM providers and models.
- Interview progress tracking and historical performance analytics.
- More detailed evaluation criteria for technical and HR interviews.

---

## Author

**Udit Rai**

B.Tech – Artificial Intelligence and Machine Learning

**GitHub:** [@mrrai17](https://github.com/mrrai17)

**Project Repository:** [AI-Powered Smart Mock Interview Platform](https://github.com/mrrai17/AI-Powered-Smart-Mock-Interview-Platform)

---

*Developed as an AI/ML project to explore practical applications of Large Language Models in interview preparation.*