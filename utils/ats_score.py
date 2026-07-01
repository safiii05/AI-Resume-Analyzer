def calculate_ats_score(skills):

    score = 30

    score += len(skills) * 3

    if score > 100:
        score = 100

    return score