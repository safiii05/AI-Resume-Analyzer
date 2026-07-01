def match_jobs(skills):

    skills = [s.lower() for s in skills]

    jobs = []

    if "python" in skills:
        jobs.append({"role": "Python Developer", "match": 92})

    if "flask" in skills:
        jobs.append({"role": "Backend Developer", "match": 90})

    if "react" in skills:
        jobs.append({"role": "Full Stack Developer", "match": 89})

    if "machine learning" in skills:
        jobs.append({"role": "ML Engineer", "match": 91})

    if "sql" in skills:
        jobs.append({"role": "Database Developer", "match": 85})

    if len(jobs) == 0:
        jobs.append({"role": "Software Developer", "match": 70})

    return jobs