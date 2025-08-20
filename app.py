from flask import Flask, render_template, jsonify, request, session
from collections import defaultdict

app = Flask(__name__)
app.secret_key = 'dev-secret'

CANDIDATES = ["Alice", "Bob", "Charlie"]
VOTES = defaultdict(int)

@app.route('/')
def index():
    return render_template('index.html', title='Simple Voting', candidates=CANDIDATES)

@app.post('/api/vote')
def vote():
    data = request.get_json(force=True) or {}
    name = data.get('name')
    if name not in CANDIDATES:
        return jsonify({'error': 'Invalid candidate'}), 400
    # simple anti-double-vote by session
    if session.get('voted'):
        return jsonify({'error': 'Already voted'}), 429
    VOTES[name] += 1
    session['voted'] = True
    return jsonify({'ok': True})

@app.get('/api/results')
def results():
    return jsonify({name: VOTES[name] for name in CANDIDATES})

if __name__ == '__main__':
    app.run(debug=True)
