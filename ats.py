
def calculate_ats(semantic_score, skill_score):
    ats_score = (
        semantic_score * 0.7 +
        skill_score * 0.3
    )

    return round(ats_score, 2)