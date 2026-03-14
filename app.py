from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = 'altoro_secret_key_2026'

# ── Demo users database ──────────────────────────────────────────
USERS = {
    'admin': {
        'password': 'admin',
        'name': 'Admin User',
        'account_number': 'AM-800001',
        'balance': 52430.75,
        'savings': 18200.00,
        'transactions': [
            {'date': '2026-03-13', 'description': 'Online Bill Pay - Electricity', 'amount': -120.50, 'type': 'debit'},
            {'date': '2026-03-12', 'description': 'Salary Credit', 'amount': 5000.00, 'type': 'credit'},
            {'date': '2026-03-10', 'description': 'ATM Withdrawal', 'amount': -200.00, 'type': 'debit'},
            {'date': '2026-03-08', 'description': 'Online Transfer', 'amount': -500.00, 'type': 'debit'},
            {'date': '2026-03-05', 'description': 'Interest Credit', 'amount': 45.20, 'type': 'credit'},
        ]
    },
    'john': {
        'password': 'john123',
        'name': 'John Smith',
        'account_number': 'AM-800002',
        'balance': 12800.50,
        'savings': 5000.00,
        'transactions': [
            {'date': '2026-03-13', 'description': 'Grocery Store', 'amount': -85.30, 'type': 'debit'},
            {'date': '2026-03-11', 'description': 'Salary Credit', 'amount': 3500.00, 'type': 'credit'},
            {'date': '2026-03-09', 'description': 'Utility Bill', 'amount': -95.00, 'type': 'debit'},
        ]
    }
}

# ── Routes ───────────────────────────────────────────────────────

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('uid', '').strip()
        password = request.form.get('passw', '').strip()
        user = USERS.get(username)
        if user and user['password'] == password:
            session['username'] = username
            session['name'] = user['name']
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid username or password. Please try again.'
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    user = USERS[session['username']]
    return render_template('dashboard.html', user=user, name=session['name'])

@app.route('/balance')
def balance():
    if 'username' not in session:
        return redirect(url_for('login'))
    user = USERS[session['username']]
    return render_template('balance.html', user=user, name=session['name'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
