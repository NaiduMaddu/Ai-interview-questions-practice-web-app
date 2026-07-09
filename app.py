from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from typing import TypedDict
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-me"  # replace with a real secret in production

DEFAULT_DURATION_MINUTES = 1
ALLOWED_DURATIONS = [1, 3, 5, 10, 15]  # minutes the user can pick from

MAX_LIVES = 5
ALLOWED_VIOLATION_TYPES = {"NO_FACE", "MULTIPLE_FACES", "LOOKING_AWAY", "TAB_SWITCH"}

model = ChatOllama(model="qwen3:0.6b")


class InputDict(TypedDict):
    response: list[str]


question_prompt = ChatPromptTemplate.from_messages([
    ('system', 'You are a professional interviewer'),
    ('human', 'Ask basic question on {role} on this role ask only one question')
])
structured_model = model.with_structured_output(InputDict)
question_chain = question_prompt | structured_model

analysis_prompt = ChatPromptTemplate.from_messages([
    ('system', 'You are a professional interview questions analyzer'),
    ('human', 'analyze the following {data} and review the interview answers and '
              'give rating out of 10 the answers are question:answers format')
])
analysis_chain = analysis_prompt | model


def generate_question(role: str) -> str:
    result = question_chain.invoke({"role": role})
    return result['response'][0]


@app.route('/', methods=['GET'])
def index():
    return render_template(
        'index.html',
        durations=ALLOWED_DURATIONS,
        default_duration=DEFAULT_DURATION_MINUTES,
    )


@app.route('/start', methods=['POST'])
def start():
    role = request.form.get('role', '').strip()
    if not role:
        return redirect(url_for('index'))

    try:
        duration = int(request.form.get('duration', DEFAULT_DURATION_MINUTES))
    except ValueError:
        duration = DEFAULT_DURATION_MINUTES
    if duration not in ALLOWED_DURATIONS:
        duration = DEFAULT_DURATION_MINUTES

    session['role'] = role
    session['qa'] = {}
    session['duration_minutes'] = duration
    session['end_time'] = (datetime.now() + timedelta(minutes=duration)).isoformat()
    session['current_question'] = generate_question(role)
    session['lives'] = MAX_LIVES
    session['violations'] = []
    session['ended_reason'] = None
    return redirect(url_for('interview'))


@app.route('/interview', methods=['GET'])
def interview():
    if 'role' not in session:
        return redirect(url_for('index'))

    if session.get('lives', MAX_LIVES) <= 0:
        return redirect(url_for('results'))

    end_time = datetime.fromisoformat(session['end_time'])
    if datetime.now() >= end_time:
        return redirect(url_for('results'))

    remaining = max(0, int((end_time - datetime.now()).total_seconds()))
    duration_minutes = session.get('duration_minutes', DEFAULT_DURATION_MINUTES)
    return render_template(
        'interview.html',
        question=session.get('current_question'),
        role=session.get('role'),
        remaining=remaining,
        total_seconds=duration_minutes * 60,
        qa_count=len(session.get('qa', {})),
        lives=session.get('lives', MAX_LIVES),
        max_lives=MAX_LIVES,
    )


@app.route('/answer', methods=['POST'])
def answer():
    if 'role' not in session:
        return redirect(url_for('index'))

    end_time = datetime.fromisoformat(session['end_time'])
    answer_text = request.form.get('answer', '').strip()
    question = session.get('current_question')

    qa = session.get('qa', {})
    if question and answer_text:
        qa[question] = answer_text
    session['qa'] = qa

    if datetime.now() >= end_time:
        return redirect(url_for('results'))

    session['current_question'] = generate_question(session['role'])
    return redirect(url_for('interview'))


@app.route('/api/log_violation', methods=['POST'])
def log_violation():
    if 'role' not in session:
        return jsonify({'error': 'no active session'}), 400

    data = request.get_json(silent=True) or {}
    v_type = data.get('type')
    details = data.get('details', '')

    if v_type not in ALLOWED_VIOLATION_TYPES:
        return jsonify({'error': 'invalid violation type'}), 400

    violations = session.get('violations', [])
    violations.append({
        'type': v_type,
        'details': details,
        'time': datetime.now().strftime('%H:%M:%S'),
    })
    session['violations'] = violations

    lives = max(0, session.get('lives', MAX_LIVES) - 1)
    session['lives'] = lives

    ended = lives <= 0
    if ended:
        session['ended_reason'] = 'proctoring'

    return jsonify({'lives': lives, 'ended': ended})


@app.route('/results', methods=['GET'])
def results():
    qa = session.get('qa', {})
    if not qa:
        analysis = "No answers were recorded during this round, so there's nothing to rate yet."
    else:
        result = analysis_chain.invoke({'data': qa})
        analysis = result.content

    return render_template(
        'results.html',
        qa=qa,
        analysis=analysis,
        role=session.get('role'),
        violations=session.get('violations', []),
        ended_reason=session.get('ended_reason'),
    )


@app.route('/reset', methods=['POST'])
def reset():
    session.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
