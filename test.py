from utils import extract_skills

text = """
python
machine learning
deep learning
sql
git
pandas
numpy
streamlit
docker
aws
data science
"""

print(extract_skills(text.lower()))
from skills import SKILLS

print(SKILLS)
print(len(SKILLS))