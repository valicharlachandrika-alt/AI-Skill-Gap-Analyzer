from flask import Flask, render_template, request
from skills import roles


app = Flask(__name__)


# HOME PAGE
@app.route("/")
def home():

    return render_template(
        "index.html",
        roles=roles.keys()
    )


# ANALYZE SKILLS
@app.route("/analyze", methods=["POST"])
def analyze():

    career = request.form["career"]

    user_skills = request.form["skills"]

    user_skills = [
        skill.strip().lower()
        for skill in user_skills.split(",")
    ]


    required_skills = roles[career]


    missing = []

    completed = []


    for skill in required_skills:

        if skill.lower() in user_skills:
            completed.append(skill)

        else:
            missing.append(skill)



    score = int(
        (len(completed) / len(required_skills))*100
    )


    return render_template(
        "result.html",
        career=career,
        score=score,
        missing=missing,
        completed=completed
    )



# OTHER PAGES

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/roadmap")
def roadmap():
    return render_template("roadmap.html")


@app.route("/topics")
def topics():
    return render_template("topics.html")


@app.route("/python")
def python_topics():
    return render_template("python topics.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/resume")
def resume():
    return render_template("resume.html")


@app.route("/login")
def login():
    return render_template("login.html")



if __name__=="__main__":
    app.run(debug=True)