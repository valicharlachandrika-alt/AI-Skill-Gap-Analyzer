roadmaps = {

"Data Scientist": [

{
"title": "Step 1: Python Programming",

"description":
"Learn Python basics, variables, loops, functions, OOP and libraries.",

"example":
"Example: Create a program to calculate student marks average.",

"code":
"""
marks = [80,90,70]

average = sum(marks)/len(marks)

print(average)
""",

"practice":
[
"Create a calculator using Python",
"Create a password generator",
"Find duplicate elements in a list"
]

},


{
"title": "Step 2: SQL Database",

"description":
"Learn database creation, queries, filtering and joining tables.",

"example":
"Example: Find employees having salary greater than 50000.",


"query":
"""
SELECT name, salary
FROM employees
WHERE salary > 50000;
""",


"practice":
[
"Write query to find highest salary employee",
"Find total number of employees",
"Use JOIN between two tables"
]

},


{
"title": "Step 3: Pandas Data Analysis",

"description":
"Learn data cleaning and analysis using Pandas library.",


"example":
"Example: Analyze student marks CSV file.",


"code":
"""
import pandas as pd

data=pd.read_csv("students.csv")

print(data.head())
""",


"practice":
[
"Remove missing values",
"Find average marks",
"Create data visualization"
]

},


{
"title": "Step 4: Machine Learning",

"description":
"Learn ML algorithms and model building.",


"example":
"Example: Predict house prices.",


"code":
"""
from sklearn.linear_model import LinearRegression

model = LinearRegression()

model.fit(X_train,y_train)
""",


"practice":
[
"Build house price prediction model",
"Build spam email classifier",
"Build student score prediction system"
]

}

]

}