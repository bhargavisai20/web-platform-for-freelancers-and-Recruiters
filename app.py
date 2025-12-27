from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- DATABASE ----------------
def get_db():
    return sqlite3.connect("database.db")

# ---------------- HOME ----------------
@app.route('/')
def home():
    return redirect('/login')

# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        db = get_db()
        cur = db.cursor()
        try:
            cur.execute(
                "INSERT INTO users VALUES (NULL, ?, ?, ?, ?)",
                (name, email, password, role)
            )
            db.commit()
            db.close()
            return redirect('/login')
        except:
            db.close()
            return "Email already registered"

    return render_template('register.html')

# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "SELECT * FROM users WHERE email=? AND password=? AND role=?",
            (email, password, role)
        )
        user = cur.fetchone()
        db.close()

        if user:
            session['user_id'] = user[0]
            session['role'] = user[4]
            return redirect('/dashboard')

        return "Invalid credentials"

    return render_template('login.html')

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')
    return render_template('dashboard.html', role=session['role'])

# ---------------- JOB LIST ----------------
@app.route('/jobs')
def jobs():
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM jobs")
    jobs = cur.fetchall()
    db.close()

    return render_template('jobs.html', jobs=jobs)

# ---------------- APPLY JOB (FREELANCER) ----------------
@app.route('/apply/<int:job_id>')
def apply(job_id):
    if 'user_id' not in session or session['role'] != 'freelancer':
        return redirect('/login')

    db = get_db()
    cur = db.cursor()

    cur.execute(
        "SELECT * FROM applications WHERE job_id=? AND freelancer_id=?",
        (job_id, session['user_id'])
    )
    if cur.fetchone():
        db.close()
        return redirect('/jobs')

    cur.execute(
        "INSERT INTO applications (job_id, freelancer_id, status) VALUES (?, ?, ?)",
        (job_id, session['user_id'], 'Pending')
    )
    db.commit()
    db.close()

    return redirect('/jobs')

# ---------------- FREELANCER: MY APPLICATIONS ----------------
@app.route('/my-applications')
def my_applications():
    if 'user_id' not in session or session['role'] != 'freelancer':
        return redirect('/login')

    db = get_db()
    cur = db.cursor()
    cur.execute("""
        SELECT applications.id, jobs.title, applications.status
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.freelancer_id = ?
    """, (session['user_id'],))
    data = cur.fetchall()
    db.close()

    return render_template('applications.html', applications=data)

# ---------------- POST JOB (RECRUITER) ----------------
@app.route('/post-job', methods=['GET', 'POST'])
def post_job():
    if 'user_id' not in session or session['role'] != 'recruiter':
        return redirect('/login')

    if request.method == 'POST':
        title = request.form['title']
        skills = request.form['skills']
        pay = request.form['pay']

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO jobs (title, skills, pay) VALUES (?, ?, ?)",
            (title, skills, pay)
        )
        db.commit()
        db.close()

        return redirect('/dashboard')

    return render_template('post_job.html')

# ---------------- RECRUITER: VIEW APPLICATIONS ----------------
@app.route('/recruiter-applications')
def recruiter_applications():
    if 'user_id' not in session or session['role'] != 'recruiter':
        return redirect('/login')

    db = get_db()
    cur = db.cursor()
    cur.execute("""
        SELECT applications.id, jobs.title, users.name, applications.status
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        JOIN users ON applications.freelancer_id = users.id
    """)
    data = cur.fetchall()
    db.close()

    return render_template('applications.html', applications=data)

# ---------------- ACCEPT / REJECT ----------------
@app.route('/update-status/<int:app_id>/<status>')
def update_status(app_id, status):
    if 'user_id' not in session or session['role'] != 'recruiter':
        return redirect('/login')

    db = get_db()
    cur = db.cursor()
    cur.execute(
        "UPDATE applications SET status=? WHERE id=?",
        (status, app_id)
    )
    db.commit()
    db.close()

    return redirect('/recruiter-applications')

# ---------------- CHAT (PAGE BASED) ----------------
@app.route('/chat/<int:app_id>', methods=['GET', 'POST'])
def chat(app_id):
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db()
    cur = db.cursor()

    if request.method == 'POST':
        message = request.form['message']
        cur.execute(
            "INSERT INTO messages (application_id, sender_id, message) VALUES (?, ?, ?)",
            (app_id, session['user_id'], message)
        )
        db.commit()

    cur.execute("""
        SELECT users.name, messages.message
        FROM messages
        JOIN users ON messages.sender_id = users.id
        WHERE messages.application_id = ?
        ORDER BY messages.id
    """, (app_id,))
    chats = cur.fetchall()
    db.close()

    return render_template('chat.html', chats=chats)

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)

