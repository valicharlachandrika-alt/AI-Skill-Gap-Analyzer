def recommend(skills):

    skills = [s.lower() for s in skills]

    if "python" in skills and "sql" in skills:
        return "Data Scientist"

    elif "java" in skills:
        return "Java Developer"

    elif "flutter" in skills:
        return "Mobile App Developer"

    elif "html" in skills and "css" in skills:
        return "Web Developer"

    else:
        return "Software Engineer"