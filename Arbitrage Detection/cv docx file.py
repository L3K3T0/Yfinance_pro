from docx import Document

# File path where the docx will be saved
docx_path = "Emmanuel_Adeyemi_CV_Feedback.docx"

# Create a new Word document
doc = Document()

# Title
doc.add_heading("CV Improvement Feedback – Emmanuel (Adeleke) Adeyemi", level=1)

# Sections of feedback
sections = {
    "General Structure": [
        "Length/Clarity: Some bullets are too detailed. Keep concise and achievement-focused.",
        "Consistency: Use strong action verbs instead of 'I' statements."
    ],
    "Personal Profile": [
        "Make profile more specific (e.g., fintech/data-driven systems).",
        "Highlight teamwork/leadership (sports, tutoring)."
    ],
    "Education": [
        "Summarise GCSEs (e.g., '10 grade 9s, 2 grade 8s including Maths, Further Maths, CS').",
        "Highlight relevant coursework in Data Science degree."
    ],
    "Skills": [
        "Create dedicated skills section:",
        "Programming: Python, R, C#, Java, SQL, Pandas, NumPy, Tidyverse, yFinance, Excel",
        "Concepts: OOP, Databases, Financial Modelling, Data Analysis, Monte Carlo, VaR",
        "Other: Tutoring, Communication, Teamwork"
    ],
    "Projects": [
        "Reframe projects with Action → Tech → Result.",
        "Cost of Living Tracker: Emphasise impact (e.g., saved time, automated updates).",
        "Independent Research: Stress scale of dataset and insights. Keep Dame Kate Bingham mention.",
        "Financial Algorithm Project: Stress insights into financial risk prediction."
    ],
    "Work Experience": [
        "Tutoring: Highlight communication, adaptability, leadership.",
        "Database Analyst: Quantify improvements (e.g., 'cleaned 5,000+ records, query speed +20%')."
    ],
    "Extracurriculars": [
        "Move orchestra & American football into Leadership/Activities section.",
        "Emphasise teamwork, discipline, resilience."
    ],
    "Minor Improvements": [
        "Add GitHub link (full URL) and LinkedIn.",
        "Consistent date formatting.",
        "Ensure formatting is uniform across sections."
    ]
}

# Add content to document
for section, bullets in sections.items():
    doc.add_heading(section, level=2)
    for bullet in bullets:
        doc.add_paragraph(f"- {bullet}")

# Save document
doc.save(docx_path)

print(f"Feedback saved as {docx_path}")
