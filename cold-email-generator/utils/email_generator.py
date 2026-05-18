from groq import Groq
from dotenv import load_dotenv
import os
import requests
from bs4 import BeautifulSoup
from PyPDF2 import PdfReader

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_website_content(url):

    try:
        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text()

        return text[:2000]

    except:
        return "No website information found."


def extract_resume_text(pdf_path):

    try:
        reader = PdfReader(pdf_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text()

        return text[:3000]

    except:
        return "No resume uploaded."


def generate_email(
    company,
    role,
    tone,
    website,
    job_description,
    resume_path
):

    website_content = extract_website_content(website)

    resume_text = extract_resume_text(resume_path)

    prompt = f"""
    Write a highly professional cold email.

    Company: {company}

    Role: {role}

    Tone: {tone}

    Job Description:
    {job_description}

    Company Website Information:
    {website_content}

    Resume Information:
    {resume_text}

    Requirements:
    - Generate subject line
    - Human-like writing
    - Personalized email
    - Mention relevant skills
    - Keep it concise
    - Strong closing statement
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content