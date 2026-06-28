# AI Resume Analyzer

## About

This project is a resume analyzer that compares a resume with a job description and calculates an ATS score. It uses Sentence Transformers (SBERT) to measure semantic similarity between the resume and the job description and combines it with skill matching to evaluate how well the resume fits the job.

## Features

* Upload resume in PDF format
* Enter a job description
* Extract text from the resume
* Clean and preprocess the text
* Extract technical skills
* Compare resume and job description using SBERT
* Calculate ATS score
* Display matched and missing skills
* Interactive web interface built with Streamlit

## Technologies Used

* Python
* Streamlit
* Sentence Transformers
* Scikit-learn
* PyTorch
* PDFPlumber
* Regular Expressions

## Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── utils.py
├── embeddings.py
├── ats.py
├── skills.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository.

```bash
git clone https://github.com/PramodMuvva/AI-Resume-Analyzer.git
```

Move into the project folder.

```bash
cd AI-Resume-Analyzer
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
streamlit run app.py
```

## How It Works

1. Upload a resume in PDF format.
2. Enter the job description.
3. The application extracts text from both inputs.
4. Technical skills are identified from the resume and the job description.
5. Sentence Transformers generate embeddings for both texts.
6. Cosine similarity is used to calculate semantic similarity.
7. ATS score is calculated using semantic similarity and skill matching.
8. The application displays the final scores along with matched and missing skills.

## Future Improvements

* Resume improvement suggestions
* Support for DOCX files
* Resume ranking for multiple job descriptions
* Downloadable report

## Author

Pramod Muvva
