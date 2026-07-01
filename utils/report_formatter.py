def format_report(result):

    report = ""

    report += "=" * 58 + "\n"
    report += "          AI RESUME SCREENING REPORT\n"
    report += "=" * 58 + "\n\n"

    report += f"👤 Candidate Name\n{result['candidate_name']}\n\n"

    report += f"📊 ATS Score\n{result['ats_score']}%\n\n"

    report += f"⭐ Resume Strength\n{result['resume_strength']}\n\n"

    report += "💻 Skills Detected\n"

    for skill in result["technical_skills"]:
        report += f"✔ {skill}\n"

    report += "\n⚠ Missing Skills\n"

    for skill in result["missing_skills"]:
        report += f"✘ {skill}\n"

    report += "\n💼 Recommended Jobs\n"

    for job in result["recommended_jobs"]:
        report += f"{job['role']} ({job['match']}%)\n"

    report += "\n📈 Overall Feedback\n"
    report += result["overall_feedback"]

    return report