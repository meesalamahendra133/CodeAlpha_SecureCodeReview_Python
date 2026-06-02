"""
SECURE PYTHON FLASK APPLICATION - FIXED VERSION
For educational comparison with vulnerable_app.py
"""

from flask import Flask, request, render_template_string, session, redirect, url_for, abort
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
import secrets
import re
import json

# ============================================================================
# SECURE F-01: Secret key from environment or generated securely
# ============================================================================
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(32))

USERS_FILE = "secure_users.json"
ALLOWED_IMAGE_DIR = os.path.abspath("static/images")

# Ensure allowed directory exists
os.makedirs(ALLOWED_IMAGE_DIR, exist_ok=True)

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f)

users = load_users()

# ============================================================================
# SECURE F-06: Input validation function
# ============================================================================
def validate_username(username):
    pattern = r'^[a-zA-Z0-9_]{3,20}$'
    return re.match(pattern, username) is not None

# ============================================================================
# SECURE F-08: Login decorator for authorization
# ============================================================================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# SECURE F-03: Safe file path handling
# ============================================================================
def safe_file_path(filename):
    # Sanitize filename - remove path separators
    filename = os.path.basename(filename)
    req_path = os.path.abspath(os.path.join(ALLOWED_IMAGE_DIR, filename))
    if not req_path.startswith(ALLOWED_IMAGE_DIR):
        abort(403)
    return req_path

# ============================================================================
# ROUTES - SECURE VERSIONS
# ============================================================================

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('welcome'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # SECURE F-05: Using hashed password comparison
        user_data = users.get(username)
        if user_data and check_password_hash(user_data['password'], password):
            session['username'] = username
            return redirect(url_for('welcome'))
        else:
            return render_template_string("<h2>Invalid credentials</h2><a href='/login'>Try again</a>", error=True)
    
    return render_template_string("""
    <h2>Login - Secure Version</h2>
    <form method="POST">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Login">
    </form>
    <a href="/register">Register</a>
    """)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # SECURE F-06: Input validation
        if not validate_username(username):
            return "Invalid username (3-20 chars, letters/numbers/underscore only)", 400
        
        if len(password) < 8:
            return "Password must be at least 8 characters", 400
        
        if username in users:
            return "Username exists", 400
        
        # SECURE F-04: Store hashed password
        users[username] = {
            'password': generate_password_hash(password),
            'created_at': str(__import__('datetime').datetime.now())
        }
        save_users(users)
        return redirect(url_for('login'))
    
    return render_template_string("""
    <h2>Register - Secure Version</h2>
    <form method="POST">
        Username: <input type="text" name="username"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" value="Register">
    </form>
    """)

@app.route('/welcome')
@login_required
def welcome():
    return f"<h2>Welcome {session['username']}!</h2><p>This is the secure version.</p><a href='/logout'>Logout</a>"

@app.route('/profile/image')
@login_required
def profile_image():
    filename = request.args.get('file', 'default.jpg')
    
    # SECURE F-03: Path traversal protection
    safe_path = safe_file_path(filename)
    
    if not os.path.exists(safe_path):
        abort(404)
    
    with open(safe_path, 'rb') as f:
        return f.read()

# ============================================================================
# SECURE: No eval() endpoint - removed completely
# ============================================================================

@app.route('/user/<username>')
@login_required
def view_user(username):
    # SECURE F-08: Only allow viewing own profile
    if username != session['username']:
        abort(403)
    return f"Your profile: {username}"

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# ============================================================================
# SECURE F-07: No debug mode in production
# ============================================================================
if __name__ == '__main__':
    # Use environment variable to control debug mode
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=debug_mode)