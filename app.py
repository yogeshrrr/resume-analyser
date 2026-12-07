from flask import Flask, render_template, request
import fitz  # PyMuPDF
import re

app = Flask(__name__)

# Namma Skills List - Idu ne AI guru!
SKILLS = ["python", "java", "sql", "html", "css", "javascript", "flask", "django", "excel", "power bi", "machine learning", "git", "c", "c++"]

def extract_text_from_pdf(pdf_file):
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text.lower()

def find_skills(text):
    found = []
    for skill in SKILLS:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found.append(skill)
    return found

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        resume_file = request.files['resume']
        job_desc = request.form['job_desc'].lower()

        resume_text = extract_text_from_pdf(resume_file)
        resume_skills = find_skills(resume_text)
        job_skills = find_skills(job_desc)

        if len(job_skills) == 0:
            return render_template('index.html', error="Guru, Job Description nalli skills siglilla, Python, SQL thara haaku!")

        matched = [s for s in job_skills if s in resume_skills]
        missing = [s for s in job_skills if s not in resume_skills]
        score = int(len(matched) / len(job_skills) * 100)

        return render_template('index.html', score=score, matched=matched, missing=missing, resume_skills=resume_skills)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
