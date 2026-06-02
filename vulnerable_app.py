"""
VULNERABLE PYTHON FLASK APPLICATION - FOR EDUCATIONAL SECURITY REVIEW ONLY
DO NOT DEPLOY IN PRODUCTION OR ON THE INTERNET
"""

from flask import Flask, request, render_template_string, session, redirect, url_for, abort
import json
import os

# ============================================================================
# VULNERABILITY F-01: Hardcoded Secret Key (HIGH)
# ============================================================================
app = Flask(__name__)
app.secret_key = "supersecretkey123"  # NEVER hardcode secrets!

# Simulated database (JSON file)
USERS_FILE = "users.json"

# Load or create user database
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f)

# Global users dictionary
users = load_users()

# HTML templates (simplified)
LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Login - Vulnerable App</title></head>
<body>
    <h2>Login</h2>
    {% if error %}<p style="color:red">{{ error }}</p>{% endif %}
    <form method="POST">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Login">
    </form>
    <a href="/register">Register</a>
</body>
</html>
"""

REGISTER_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Register - Vulnerable App</title></head>
<body>
    <h2>Register</h2>
    {% if error %}<p style="color:red">{{ error }}</p>{% endif %}
    <form method="POST">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Register">
    </form>
</body>
</html>
"""

WELCOME_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Welcome</title></head>
<body>
    <h2>Welcome, {{ username }}!</h2>
    <p>This is your profile page.</p>
    <a href="/profile/image?file=default.jpg">View Profile Image</a><br>
    <a href="/logout">Logout</a>
</body>
</html>
"""

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('welcome'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    # ========================================================================
    # VULNERABILITY F-05: Weak Authentication Logic (MEDIUM)
    # This simulates SQL injection vulnerability in the logic
    # ========================================================================
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # VULNERABLE: Direct comparison without hashing
        # Also vulnerable to logic bypass (simulated injection)
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('welcome'))
        else:
            return render_template_string(LOGIN_TEMPLATE, error="Invalid credentials")
    
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/register', methods=['GET', 'POST'])
def register():
    # ========================================================================
    # VULNERABILITY F-04: Plaintext Password Storage (CRITICAL)
    # VULNERABILITY F-06: Missing Input Validation (MEDIUM)
    # ========================================================================
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # NO INPUT VALIDATION - allows any characters including script tags
        if username in users:
            return render_template_string(REGISTER_TEMPLATE, error="Username exists")
        
        # VULNERABLE: Storing password in plaintext
        users[username] = password
        save_users(users)
        return redirect(url_for('login'))
    
    return render_template_string(REGISTER_TEMPLATE)

@app.route('/welcome')
def welcome():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    # ========================================================================
    # VULNERABILITY F-08: Insecure Direct Object Reference (MEDIUM)
    # No authorization check - any logged-in user can view any profile
    # ========================================================================
    username = session['username']
    return render_template_string(WELCOME_TEMPLATE, username=username)

@app.route('/profile/image')
def profile_image():
    # ========================================================================
    # VULNERABILITY F-03: Path Traversal (HIGH)
    # Arbitrary file read
    # ========================================================================
    filename = request.args.get('file', 'default.jpg')
    
    # VULNERABLE: Direct path concatenation without sanitization
    # Attack: /profile/image?file=../../../../etc/passwd
    try:
        with open(f"static/images/{filename}", 'rb') as f:
            return f.read()
    except:
        abort(404)

# ============================================================================
# VULNERABILITY F-02: Command Injection via eval() (CRITICAL)
# This endpoint should NEVER exist in real applications
# ============================================================================
@app.route('/debug/eval')
def debug_eval():
    """
    DANGEROUS: This endpoint evaluates arbitrary Python code.
    Example attack: /debug/eval?expr=__import__('os').system('whoami')
    """
    expr = request.args.get('expr', '2+2')
    try:
        # VULNERABLE: eval() on user input = Remote Code Execution
        result = eval(expr)
        return f"Expression: {expr}<br>Result: {result}"
    except Exception as e:
        return f"Error: {e}"

@app.route('/user/<username>')
def view_user(username):
    # ========================================================================
    # VULNERABILITY F-08 (continued): IDOR - No permission check
    # ========================================================================
    if username in users:
        # VULNERABLE: Exposes whether user exists
        # Also no check if viewer is authorized
        return f"User: {username}<br>Profile exists"
    return "User not found", 404

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# ============================================================================
# VULNERABILITY F-07: Debug Mode Enabled (LOW/MEDIUM)
# ============================================================================
if __name__ == '__main__':
    # NEVER use debug=True in production!
    app.run(host='0.0.0.0', port=5000, debug=True)