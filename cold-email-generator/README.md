## Project Title :
 AI Cold Email Generator
## Project Overview
An AI-powered Cold Email Generator built using Flask, Groq API, and Python. This application helps users generate personalized cold emails using resume uploads, job descriptions, company website information, and customizable tones.
## Features
✅ AI-generated cold emails
✅ Resume PDF upload support
✅ Job description analysis
✅ Company website scraping
✅ Multiple email tones
Professional
Friendly
Confident
Formal
✅ Download generated email as PDF
✅ Email history using SQLite database
✅ Modern responsive UI
✅ Copy-to-clipboard feature
✅ Loading animation
## Tech Stack
Python
Flask
Groq API
HTML
CSS
SQLite
BeautifulSoup
PyPDF2
ReportLab
## Project Structure
cold-email-generator/
│
├── app.py
├── database.db
├── .env
├── uploads/
│
├── templates/
│ ├── index.html
│ └── history.html
│
├── utils/
│ └── email_generator.py
## Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/cold-email-generator.git
cd cold-email-generator
2️⃣ Install Dependencies
pip install flask groq python-dotenv requests beautifulsoup4 PyPDF2 reportlab
3️⃣ Create .env File
Environment
GROQ_API_KEY=your_groq_api_key
4️⃣ Run Application
python app.py
🌐 Open in Browser
http://127.0.0.1:5000
## Screenshots
![Home Page](screenshots/Home%20page.png)
![demo page](screenshots/demo.png)
![Generated Email](screenshots/email.png)
![options](screenshots/options.png)
## Future Improvements
-LinkedIn message generation
-Email templates
-Authentication system
-Deployment on Render
-AI resume matching
-Dark/Light mode toggle
## How it works
-User enters company details
-Uploads resume PDF
-Adds job description
-Selects email tone
-AI generates personalized cold email
-User can:
    Copy email
    Download PDF
    View email history
## Example use cases
-Internship applications
-Job outreach
-Networking emails
-Freelance proposals
-Recruiter communication
## Author
Deepika Vidiyala