# Internship and Fresher Job Seeker System

## Run
    pip install -r requirements.txt
    streamlit run app.py

## How matching works
1. Text is read from the resume PDF.
2. Known skills (taken from jobs.csv) are searched in that text.
3. TF-IDF turns skills into numbers; rare skills get more weight.
4. Cosine similarity compares your skills with each job (0 to 100%).

The jobs and companies in jobs.csv are made-up sample data.
