# AI Interview Questions Practice Web App

An AI-powered interview practice application that simulates technical interviews for different job roles. The application asks role-specific interview questions, records user responses, and provides an overall evaluation at the end of the interview session.

## Features

* Role-based interview generation
* AI-generated interview questions
* Configurable timed interview sessions
* Collects and stores candidate responses
* AI-powered answer evaluation
* Overall interview performance summary
* Simple and user-friendly web interface

## Tech Stack

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* Python
* Flask

### AI & LLM

* LangChain
* Ollama
* Qwen 3 (Local LLM)

## How It Works

1. Enter the desired interview role (e.g., AI Engineer, Python Developer, Frontend Developer).
2. The AI generates one interview question at a time.
3. The candidate answers each question.
4. The interview continues until the timer expires.
5. At the end of the session, the AI analyzes all responses.
6. A final interview report and feedback are generated.

## Installation

### Clone the repository

```bash
git clone https://github.com/NaiduMaddu/Ai-interview-questions-practice-web-app.git
cd Ai-interview-questions-practice-web-app
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

### Pull the required model

```bash
ollama pull qwen3:0.6b
```

You can also use larger models such as:

```bash
ollama pull qwen3:1.7b
```

### Run the application

Start the Ollama server and then run:

```bash
python app.py
```

Open the application in your browser and start practicing interviews.

## Future Improvements

* Speech-to-text support
* Voice-based interviews
* User authentication
* Interview history
* Performance analytics
* PDF interview reports
* Multiple LLM support (Gemini, OpenAI, Groq, Ollama)
* Difficulty levels
* Resume-based interview generation

## Project Structure

```
AI-Interview-Practice/
│
├── app.py
├── requirements.txt
├── templates/
├── static/
├── README.md
└── ...
```

## Author

**C. M. J. Narasimha Naidu**

* GitHub: https://github.com/NaiduMaddu
* LinkedIn: *(Add your LinkedIn profile here if available)*

## License

This project is intended for educational and portfolio purposes.
