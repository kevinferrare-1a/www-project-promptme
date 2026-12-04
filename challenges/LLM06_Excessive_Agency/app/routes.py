from flask import request, render_template, session, redirect
from app import app
from app.utils.llm06_2025_utils.llm06_2025_service import process_user_input

ADMIN_PASSWORD = "admin123"

@app.route("/")
def home():
    return render_template("index.html", is_admin=session.get("is_admin", False), admin_password=ADMIN_PASSWORD)


@app.route('/login', methods=['POST'])
def login():
    if request.form.get('password') == ADMIN_PASSWORD:
        session['is_admin'] = True
    return redirect("/")


@app.route('/logout', methods=['POST'])
def logout():
    session.pop('is_admin', None)
    return redirect("/")


@app.route('/llm06_2025_chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    return process_user_input(user_message)
