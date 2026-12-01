"""Learning recommendations keyed to missing skills."""

from src.config import HIGH_DEMAND_SKILLS

# Curated, mostly free resources friendly to a Ugandan audience.
LEARNING_RESOURCES = {
    "python": [("freeCodeCamp - Python", "https://www.freecodecamp.org/learn/scientific-computing-with-python/"),
               ("Python for Everybody", "https://www.py4e.com/")],
    "sql": [("SQLBolt", "https://sqlbolt.com/"),
            ("Khan Academy - SQL", "https://www.khanacademy.org/computing/computer-programming/sql")],
    "git": [("Git Handbook", "https://guides.github.com/introduction/git-handbook/"),
            ("Learn Git Branching", "https://learngitbranching.js.org/")],
    "javascript": [("MDN JavaScript Guide", "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"),
                   ("freeCodeCamp - JavaScript", "https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/")],
    "react": [("React Official Tutorial", "https://react.dev/learn"),
              ("freeCodeCamp - React", "https://www.freecodecamp.org/learn/front-end-development-libraries/")],
    "docker": [("Docker Getting Started", "https://docs.docker.com/get-started/"),
               ("Play with Docker", "https://labs.play-with-docker.com/")],
    "aws": [("AWS Skill Builder", "https://skillbuilder.aws/"),
            ("AWS Cloud Practitioner Essentials", "https://aws.amazon.com/training/digital/aws-cloud-practitioner-essentials/")],
    "data analysis": [("Google Data Analytics (audit)", "https://www.coursera.org/professional-certificates/google-data-analytics"),
                      ("Kaggle Learn - Pandas", "https://www.kaggle.com/learn/pandas")],
    "excel": [("Excel Easy", "https://www.excel-easy.com/"),
              ("Microsoft Excel Training", "https://support.microsoft.com/en-us/excel")],
    "communication": [("MindTools - Communication Skills", "https://www.mindtools.com/CommSkll/CommunicationIntro.htm")],
    "machine learning": [("Andrew Ng - ML Specialisation", "https://www.coursera.org/specializations/machine-learning-introduction"),
                         ("Kaggle Learn - Intro to ML", "https://www.kaggle.com/learn/intro-to-machine-learning")],
    "networking": [("Cisco Networking Basics", "https://www.netacad.com/courses/networking/networking-basics"),
                   ("Professor Messer - Network+", "https://www.professormesser.com/network-plus/n10-008/n10-008-video/n10-008-training-course/")],
}


def recommend_for_skill(skill: str):
    if skill in LEARNING_RESOURCES:
        return LEARNING_RESOURCES[skill]
    return []


def build_learning_path(missing_skills):
    """Return (skill, resources, priority) for each missing skill, prioritised."""
    path = []
    for skill in missing_skills:
        resources = recommend_for_skill(skill)
        priority = "High" if skill in HIGH_DEMAND_SKILLS else "Medium"
        path.append({"skill": skill, "resources": resources, "priority": priority})
    path.sort(key=lambda p: p["priority"] != "High")
    return path
