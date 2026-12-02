def analyze_skill_gap(student_skills, career):

    # Convert student skills into lowercase
    student_skills = [
        skill.strip().lower()
        for skill in student_skills
    ]

    # Get required skills for selected career
    required_skills = [
        skill.strip()
        for skill in career["required_skills"].split(",")
    ]

    available_skills = []
    missing_skills = []

    for skill in required_skills:

        if skill.lower() in student_skills:
            available_skills.append(skill)
        else:
            missing_skills.append(skill)

    return {
        "available_skills": available_skills,
        "missing_skills": missing_skills,
        "total_required": len(required_skills)
    }