from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_voting_system'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# ----------------- Authentication -----------------

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            session['name'] = user['name']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        name = request.form['name']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        if user:
            flash('Username already exists!', 'danger')
        else:
            conn.execute('INSERT INTO users (username, password, role, name) VALUES (?, ?, ?, ?)',
                         (username, generate_password_hash(password), 'voter', name))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            conn.close()
            return redirect(url_for('login'))
        conn.close()
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

# ----------------- Dashboard -----------------

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if session['role'] == 'admin':
        return render_template('admin_dashboard.html')
    else:
        # Voter dashboard: fetch positions and candidates
        conn = get_db_connection()
        positions = conn.execute('SELECT * FROM positions').fetchall()
        candidates_by_position = {}
        for pos in positions:
            cands = conn.execute('SELECT * FROM candidates WHERE position_id = ?', (pos['id'],)).fetchall()
            candidates_by_position[pos['id']] = cands
        
        # Check what the user has already voted for
        user_votes = conn.execute('SELECT position_id FROM votes WHERE user_id = ?', (session['user_id'],)).fetchall()
        voted_positions = [v['position_id'] for v in user_votes]
        
        conn.close()
        return render_template('voter_dashboard.html', positions=positions, candidates=candidates_by_position, voted_positions=voted_positions)

# ----------------- Admin Management -----------------

@app.route('/admin/manage_admins', methods=['GET', 'POST'])
def manage_admins():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        name = request.form['name']
        
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        if user:
            flash('Username already exists!', 'danger')
        else:
            conn.execute('INSERT INTO users (username, password, role, name) VALUES (?, ?, ?, ?)',
                         (username, generate_password_hash(password), 'admin', name))
            conn.commit()
            flash('Administrator created successfully!', 'success')
            
    admins = conn.execute('SELECT id, username, name FROM users WHERE role = "admin"').fetchall()
    conn.close()
    return render_template('manage_admins.html', admins=admins)

@app.route('/admin/delete_admin/<int:id>')
def delete_admin(id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    if id == session['user_id']:
        flash('You cannot delete yourself!', 'danger')
        return redirect(url_for('manage_admins'))
        
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Administrator deleted successfully.', 'success')
    return redirect(url_for('manage_admins'))

@app.route('/admin/manage_positions', methods=['GET', 'POST'])
def manage_positions():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    if request.method == 'POST':
        title = request.form['title']
        
        pos = conn.execute('SELECT * FROM positions WHERE title = ?', (title,)).fetchone()
        if pos:
            flash('Position already exists!', 'danger')
        else:
            conn.execute('INSERT INTO positions (title) VALUES (?)', (title,))
            conn.commit()
            flash('Position created successfully!', 'success')
            
    positions = conn.execute('SELECT * FROM positions').fetchall()
    conn.close()
    return render_template('manage_positions.html', positions=positions)

@app.route('/admin/delete_position/<int:id>')
def delete_position(id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    conn.execute('DELETE FROM positions WHERE id = ?', (id,))
    # Cascade delete candidates
    conn.execute('DELETE FROM candidates WHERE position_id = ?', (id,))
    # Cascade delete votes
    conn.execute('DELETE FROM votes WHERE position_id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Position deleted.', 'success')
    return redirect(url_for('manage_positions'))

@app.route('/admin/manage_candidates', methods=['GET', 'POST'])
def manage_candidates():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    if request.method == 'POST':
        name = request.form['name']
        position_id = request.form['position_id']
        bio = request.form['bio']
        
        conn.execute('INSERT INTO candidates (name, position_id, bio) VALUES (?, ?, ?)', (name, position_id, bio))
        conn.commit()
        flash('Candidate added successfully!', 'success')
            
    candidates = conn.execute('''
        SELECT c.id, c.name, c.bio, p.title as position_title 
        FROM candidates c 
        JOIN positions p ON c.position_id = p.id
    ''').fetchall()
    positions = conn.execute('SELECT * FROM positions').fetchall()
    conn.close()
    return render_template('manage_candidates.html', candidates=candidates, positions=positions)

@app.route('/admin/delete_candidate/<int:id>')
def delete_candidate(id):
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    conn.execute('DELETE FROM candidates WHERE id = ?', (id,))
    conn.execute('DELETE FROM votes WHERE candidate_id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Candidate deleted.', 'success')
    return redirect(url_for('manage_candidates'))

@app.route('/admin/results')
def poll_results():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    positions = conn.execute('SELECT * FROM positions').fetchall()
    
    results = {}
    for pos in positions:
        query = '''
            SELECT c.name, COUNT(v.id) as vote_count
            FROM candidates c
            LEFT JOIN votes v ON c.id = v.candidate_id
            WHERE c.position_id = ?
            GROUP BY c.id
            ORDER BY vote_count DESC
        '''
        res = conn.execute(query, (pos['id'],)).fetchall()
        results[pos['title']] = res
        
    conn.close()
    return render_template('poll_results.html', results=results)

# ----------------- User Voting -----------------

@app.route('/vote', methods=['POST'])
def vote():
    if 'user_id' not in session or session['role'] != 'voter':
        return redirect(url_for('login'))
        
    position_id = request.form['position_id']
    candidate_id = request.form.get('candidate_id')
    
    if not candidate_id:
        flash('Please select a candidate.', 'warning')
        return redirect(url_for('dashboard'))
        
    conn = get_db_connection()
    
    # Check if already voted for this position
    existing_vote = conn.execute('SELECT * FROM votes WHERE user_id = ? AND position_id = ?', 
                                 (session['user_id'], position_id)).fetchone()
    
    if existing_vote:
        flash('You have already voted for this position!', 'danger')
    else:
        conn.execute('INSERT INTO votes (user_id, candidate_id, position_id) VALUES (?, ?, ?)',
                     (session['user_id'], candidate_id, position_id))
        conn.commit()
        flash('Vote cast successfully!', 'success')
        
    conn.close()
    return redirect(url_for('dashboard'))

# ----------------- Profile Management -----------------

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
        
    conn = get_db_connection()
    if request.method == 'POST':
        if 'update_profile' in request.form:
            name = request.form['name']
            conn.execute('UPDATE users SET name = ? WHERE id = ?', (name, session['user_id']))
            conn.commit()
            session['name'] = name
            flash('Profile updated successfully!', 'success')
            
        elif 'update_password' in request.form:
            old_password = request.form['old_password']
            new_password = request.form['new_password']
            
            user = conn.execute('SELECT password FROM users WHERE id = ?', (session['user_id'],)).fetchone()
            if check_password_hash(user['password'], old_password):
                conn.execute('UPDATE users SET password = ? WHERE id = ?', 
                             (generate_password_hash(new_password), session['user_id']))
                conn.commit()
                flash('Password updated successfully!', 'success')
            else:
                flash('Incorrect old password!', 'danger')
                
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    conn.close()
    return render_template('profile.html', user=user)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
