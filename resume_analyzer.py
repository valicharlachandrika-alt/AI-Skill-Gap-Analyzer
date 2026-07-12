required_skills = [
"Python",
"SQL",
"Machine Learning",
"Pandas"
]

resume_skills = [
"Python",
"SQL"
]

missing = list(
set(required_skills)
-
set(resume_skills)
)

print("Missing Skills")
print(missing)