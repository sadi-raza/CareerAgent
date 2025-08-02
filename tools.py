# 📁 tools/roadmap_generator.py

def get_career_roadmap(career_field: str) -> dict:
    """
    Returns a roadmap of skills and learning tips for a given career path.
    """

    career_field = career_field.lower().strip()

    roadmaps = {
        "data science": {
            "skills": [
                "Python programming",
                "Statistics & Probability",
                "Machine Learning",
                "Data Visualization (e.g., Matplotlib, Seaborn)",
                "SQL & Databases"
            ],
            "resources": [
                "Coursera: Data Science Specialization",
                "Kaggle: Python & ML Projects",
                "Book: Python for Data Analysis by Wes McKinney"
            ]
        },
        "cybersecurity": {
            "skills": [
                "Network fundamentals",
                "Linux & system administration",
                "Penetration testing",
                "Cryptography",
                "Risk assessment & threat modeling"
            ],
            "resources": [
                "TryHackMe: Beginner to Pro",
                "Cybrary: Security Analyst Path",
                "Book: The Web Application Hacker’s Handbook"
            ]
        },
        "ui/ux design": {
            "skills": [
                "Design thinking & user research",
                "Wireframing & prototyping",
                "Tools like Figma or Adobe XD",
                "Usability testing",
                "Visual design principles"
            ],
            "resources": [
                "Google UX Design Certificate",
                "Book: Don't Make Me Think by Steve Krug",
                "Practice: Redesign an app’s interface"
            ]
        }
    }

    return roadmaps.get(career_field, {
        "skills": [],
        "resources": ["No roadmap found for this career. Try another keyword."]
    })
