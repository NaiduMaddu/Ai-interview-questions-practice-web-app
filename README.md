# AI Mock Interview Practice Web App

A Flask-based mock interview simulator that asks role-specific questions using a locally-hosted LLM (via Ollama + LangChain), times your responses, rates your answers at the end, and proctors the session through your webcam to flag unusual activity.

## Features

- **Role-based questions** — enter any role (e.g. "Backend Developer") and get one AI-generated question at a time
- **Timed rounds** — pick a duration (1, 3, 5, 10, or 15 minutes); the round auto-submits when time runs out
- **AI-generated rating** — at the end, your full Q&A transcript is analyzed and scored out of 10
- **Live webcam proctoring** — flags unusual activity during the interview:
  - No face visible in frame
  - Multiple faces detected
  - Looking away from the screen for a sustained period
  - Switching tabs or windows
- **5-life system** — each flagged violation costs a life; the interview auto-ends after 5 flags
- **Proctoring report** — the results page shows a full timeline of what was flagged and when
- **Session-based state** — no database required, everything lives in the Flask session for the duration of a round

## Tech Stack

- **Backend:** Flask, LangChain, LangChain-Ollama
- **LLM:** Locally-hosted via [Ollama](https://ollama.com) (default model: `qwen3:0.6b`)
- **Frontend:** Vanilla HTML/CSS/JS, no build step
- **Proctoring:** [face-api.js](https://github.com/justadudewhohacks/face-api.js) (TinyFaceDetector + 68-point landmarks) running entirely in-browser, loaded from a CDN — no local model files to manage

## Setup

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running locally
- The `qwen3:0.6b` model pulled:
  ```bash
  ollama pull qwen3:0.6b
  ```

### Install

```bash
pip install -r requirements.txt
```

### Run

```bash
python app.py
```

Open **`http://127.0.0.1:5000`** in your browser.

> ⚠️ Use `127.0.0.1` or `localhost` specifically — camera access for proctoring is blocked by browsers on any other address served over plain HTTP.

## Usage

1. On the home page, enter the role you're preparing for and pick a round length.
2. Grant camera access when prompted — this powers the proctoring feature. If denied or unavailable, the interview still runs, just without proctoring.
3. Answer each question as it's generated. A new question loads automatically after each submission.
4. The round ends when the timer runs out, or earlier if 5 unusual-activity flags are triggered.
5. Review your rated results and (if any) the proctoring timeline.
6. Click "Start a new round" to reset and try again.

## Project Structure

```
.
├── app.py                  # Flask app: routes, session state, LLM chains
├── requirements.txt
├── static/
│   └── style.css           # Night interview room theme
└── templates/
    ├── index.html          # Role + duration selection
    ├── interview.html      # Live question, timer, camera preview, lives
    └── results.html        # Rating, transcript, proctoring report
```

## Notes

- All state (current question, answers, lives, violation log) lives in the Flask session — restarting the server or clearing cookies resets everything.
- Proctoring thresholds (how long you can look away before it counts, cooldown between flags, etc.) are tunable in the `<script>` block at the bottom of `interview.html`.
- `app.secret_key` in `app.py` is a placeholder — set a real secret key before deploying anywhere beyond local testing.
