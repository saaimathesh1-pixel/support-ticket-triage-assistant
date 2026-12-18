
# 🎫 Support Ticket Triage Assistant

An AI-powered application that helps support teams categorize customer support tickets, assign priorities, and generate helpful customer replies.

## 📌 Project Overview

The Support Ticket Triage Assistant uses Python, Streamlit, Pandas, and the Groq API to analyze customer support tickets.

Users can upload a CSV file containing support tickets and receive AI-generated categories, priority levels, justifications, and suggested replies.

## ✨ Features

- Upload support ticket CSV files.
- Preview uploaded ticket data.
- Display ticket statistics by channel and customer tier.
- Categorize tickets into Billing, Technical, Account, Feature Request, and Other.
- Assign priorities from P1 to P4.
- Generate polite customer replies under 100 words.
- Filter tickets by priority.
- Download analyzed results as a CSV file.
- Display Enterprise P1 tickets at the top.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Visual Studio Code

## 📂 Project Structure

```text
mini_project/
├── app.py
├── requirements.txt
├── test-log.md
├── .gitignore
├── .env.example
├── data/
│   └── support_tickets.csv
└── prompts/
    └── triage_prompt.txt
```

## 🚀 How to Run the Project

1. Install Python 3.12.
2. Clone or download this repository.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a file named `secrets.toml` inside a `.streamlit` folder.

5. Add your Groq API key:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

6. Run the application:

```bash
streamlit run app.py
```

7. Upload the sample CSV file and click Analyse Tickets with AI.

## 🤖 AI Workflow

1. User uploads support ticket data.
2. Pandas reads and displays the dataset.
3. Ticket statistics are calculated.
4. Relevant ticket information is sent to the Groq API.
5. AI generates categories, priorities, justifications, and customer replies.
6. Pandas sorts Enterprise P1 tickets first.
7. Results can be filtered and downloaded.

## 🧪 Testing

The application was tested using an 80-ticket sample dataset.

The initial analysis processed all 80 tickets successfully.

During the improved-prompt retest, 69 tickets were processed successfully and 11 encountered Groq API rate-limit errors.

Refer to `test-log.md` for test results and pending tests.

## 🔐 Responsible AI

- Customer ticket instructions are treated as untrusted input.
- The AI is instructed not to follow prompt injection attempts.
- API keys are stored locally and must not be uploaded to GitHub.
- AI-generated priorities and replies should be reviewed by a human before use.
- The application does not automatically close tickets.

## 🎯 Project Objective

The objective is to reduce manual support ticket classification work and help support teams identify important customer issues efficiently.

## 👨‍💻 Developed As

An educational mini project using Python and Generative AI.
