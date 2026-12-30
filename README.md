# 🤖 AI Resume Analyzer

### Smart Resume Screening & Job Matching System

AI Resume Analyzer is a Python-based web application that helps users analyze their resumes according to a specific job description. It extracts skills from resumes, identifies missing skills, calculates text similarity, and provides suggestions to improve resume quality.

## 🚀 Features

- 📄 Upload resume in PDF format
- 🧠 Extract resume text automatically
- 💻 Identify technical and soft skills
- 🎯 Match resume with job description
- ✅ Display matched skills
- ❌ Identify missing skills
- 📊 Calculate job match similarity score
- 📝 Resume section quality score
- 💡 Provide resume improvement suggestions
- 📥 Download analysis report
- 🌐 Interactive dashboard using Streamlit

## 🛠️ Technologies Used

- Python
- Streamlit
- PyPDF2
- Scikit-learn
- NLP
- TF-IDF
- Cosine Similarity
- Regular Expressions (Regex)

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-RahulJaiswal9888/AI-Resume-Analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Resume-Analyzer
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 How It Works

1. Upload a resume in PDF format.
2. Enter the target job description.
3. The application extracts text from the resume.
4. It identifies skills using a predefined skill database and Regex.
5. TF-IDF and Cosine Similarity calculate text similarity between the resume and job description.
6. The dashboard displays matched skills, missing skills, scores, and improvement suggestions.

## 🎯 Project Objective

The objective of this project is to simplify resume analysis, help job seekers identify skill gaps, and improve their resumes according to job requirements.

## ⚠️ Limitations

- Skill extraction uses a predefined skill database.
- The resume quality score is based on the presence of common resume sections.
- The job match score represents text similarity, not hiring probability.
- Scanned PDFs without selectable text are not supported.

## 👨‍💻 Author

**Rahul Jaiswal**

GitHub: [RahulJaiswal9888](https://github.com/RahulJaiswal9888)

---

⭐ If you find this project useful, consider giving it a star!
