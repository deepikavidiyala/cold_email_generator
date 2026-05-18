import sqlite3
import os

from flask import (
    Flask,
    render_template,
    request,
    send_file
)

from reportlab.pdfgen import canvas

from utils.email_generator import generate_email


app = Flask(__name__)


# =========================
# DATABASE SETUP
# =========================

conn = sqlite3.connect(
    'database.db',
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute('''

CREATE TABLE IF NOT EXISTS emails(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    company TEXT,

    role TEXT,

    tone TEXT,

    email TEXT

)

''')

conn.commit()


# =========================
# UPLOAD FOLDER
# =========================

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# =========================
# HOME PAGE
# =========================

@app.route('/')
def home():

    return render_template(
        'index.html',
        email=None
    )


# =========================
# GENERATE EMAIL
# =========================

@app.route(
    '/generate',
    methods=['POST']
)

def generate():

    company = request.form['company']

    role = request.form['role']

    tone = request.form['tone']

    website = request.form['website']

    job_description = request.form['job_description']

    resume = request.files['resume']

    resume_path = ""

    if resume and resume.filename != "":

        resume_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            resume.filename
        )

        resume.save(resume_path)

    email = generate_email(

        company,
        role,
        tone,
        website,
        job_description,
        resume_path

    )

    # SAVE TO DATABASE

    cursor.execute(

        '''

        INSERT INTO emails(
            company,
            role,
            tone,
            email
        )

        VALUES(?,?,?,?)

        ''',

        (
            company,
            role,
            tone,
            email
        )

    )

    conn.commit()

    return render_template(

        'index.html',
        email=email

    )


# =========================
# DOWNLOAD PDF
# =========================
@app.route('/download')
def download_pdf():

    email_content = request.args.get("email")

    pdf_path = "generated_email.pdf"

    c = canvas.Canvas(pdf_path)

    width, height = 600, 800

    y = 750

    max_chars = 80

    lines = []

    for paragraph in email_content.split('\n'):

        while len(paragraph) > max_chars:

            lines.append(paragraph[:max_chars])

            paragraph = paragraph[max_chars:]

        lines.append(paragraph)

    for line in lines:

        c.drawString(40, y, line)

        y -= 20

        if y < 50:

            c.showPage()

            y = 750

    c.save()

    return send_file(
        pdf_path,
        as_attachment=True
    )


# =========================
# EMAIL HISTORY
# =========================

@app.route('/history')

def history():

    cursor.execute(

        "SELECT * FROM emails ORDER BY id DESC"

    )

    emails = cursor.fetchall()

    return render_template(

        'history.html',
        emails=emails

    )


# =========================
# RUN APP
# =========================

if __name__ == "__main__":

    app.run(debug=True)