def get_career_roadmap(career_name):

    roadmaps = {
        "AI/ML Engineer": [
            "Learn Python Programming",
            "Learn Mathematics and Statistics",
            "Study NumPy and Pandas",
            "Learn Machine Learning Algorithms",
            "Study Deep Learning",
            "Build AI and ML Projects"
        ],

        "Data Scientist": [
            "Learn Python Programming",
            "Learn Statistics and Probability",
            "Study SQL",
            "Learn NumPy and Pandas",
            "Learn Data Visualization",
            "Build Data Science Projects"
        ],

        "Python Developer": [
            "Learn Python Basics",
            "Study Object Oriented Programming",
            "Learn Data Structures",
            "Study SQL and Databases",
            "Learn Git and GitHub",
            "Build Python Applications"
        ],

        "Web Developer": [
            "Learn HTML",
            "Learn CSS",
            "Study JavaScript",
            "Learn React",
            "Understand Backend Development",
            "Build Web Projects"
        ],

        "Cyber Security Analyst": [
            "Learn Computer Networking",
            "Study Linux",
            "Learn Python Basics",
            "Understand Cyber Security Concepts",
            "Study Ethical Hacking Basics",
            "Practice in Safe Cyber Security Labs"
        ]
    }

    return roadmaps.get(
        career_name,
        ["Explore the career and learn its basic skills"]
    )