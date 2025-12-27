A web-based freelance platform built using Flask and SQLite, designed to connect Freelancers and Recruiters.
Freelancers can apply for jobs, track application status, and chat with recruiters, while recruiters can post jobs, manage applications, and communicate with candidates.

🚀 Features
🔐 Authentication

User Registration & Login

Role-based access: Freelancer / Recruiter

Secure session handling

👩‍💻 Freelancer Features

Browse available freelance jobs

Apply for jobs

View application status (Pending / Accepted / Rejected)

Chat with recruiters after applying

🧑‍💼 Recruiter Features

Post freelance job listings

View freelancer applications

Accept or reject applications

Chat with freelancers

💬 Chat System

Application-based chat

Messages stored in database

Real-time communication using SocketIO

🛠️ Tech Stack

Backend: Python (Flask)

Frontend: HTML, CSS

Database: SQLite

Real-Time Messaging: Flask-SocketIO

Deployment Ready: Render / Cloud platforms

📁 Project Structure
freelance_platform/
│
├── app.py
├── database.db
├── db_setup.py
├── requirements.txt
│
├── static/
│   └── style.css
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── jobs.html
│   ├── post_job.html
│   ├── applications.html
│   ├── chat.html
│   └── forgotpassword.html

⚙️ Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/bhargavisai20/web-platform-for-freelancers-and-Recruiters.git
cd freelance-platform

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Setup Database
python db_setup.py

4️⃣ Run Application
python app.py

5️⃣ Open in Browser
http://127.0.0.1:5000

📄 requirements.txt
flask
🌐 Deployment

This application can be deployed on Render, Railway, or any cloud platform that supports Python Flask applications.

🌐 Deployment

This application can be deployed on Render, Railway, or any cloud platform that supports Python Flask applications.
