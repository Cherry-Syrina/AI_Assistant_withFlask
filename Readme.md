# AI Personal Assistant (Flask + Groq)

A simple AI-powered web assistant built with Flask and Groq API. It can answer your questions and summarize emails instantly.

## Features

- **Ask Anything** – Get helpful answers from an AI assistant
- **Email Summarizer** – Paste any email and get a 2-3 sentence summary

## Tech Stack

- Python + Flask
- Groq API (LLaMA 3.3 70B model)
- HTML, CSS (Frontend)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Cherry-Syrina/AI_Assistant_withFlask.git
cd AI_Assistant_withFlask
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your free Groq API key

- Go to [console.groq.com](https://console.groq.com)
- Sign up and create an API key (it's free!)

### 4. Create a `.env` file

Create a file named `.env` in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the app

```bash
python main.py
```

Open your browser and go to `http://127.0.0.1:5000`

## Project Structure

```
AI_Assistant_withFlask/
├── main.py          # Flask backend
├── requirements.txt # Python dependencies
├── .env             # API key (do NOT push to GitHub)
├── .gitignore       # Ignores .env file
├── static/
│   └── style.css    # Styling
└── templates/
    └── index.html   # Frontend UI
```

## Important

Never share or push your `.env` file to GitHub. It is already added to `.gitignore`.
