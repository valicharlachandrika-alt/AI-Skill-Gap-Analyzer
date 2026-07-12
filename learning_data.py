learning_content = {
    "python": {

        "variables": {
            "title": "Variables",
            "definition": "Variables are used to store data values.",

            "example": """name = "Chandrika"
age = 20

print(name)
print(age)""",

            "output": """Chandrika
20""",

            "practice": "Create a variable called student_name and print it.",

            "youtube": "https://www.youtube.com/watch?v=kqtD5dpn9C8",
            "docs": "https://docs.python.org/3/tutorial/introduction.html",
            "practice_link": "https://www.w3schools.com/python/python_variables.asp"
        },

        "loops": {
            "title": "Loops",
            "definition": "Loops are used to repeat a block of code multiple times.",

            "example": """for i in range(1,6):
    print(i)""",

            "output": """1
2
3
4
5""",

            "practice": "Print numbers from 1 to 10 using a loop.",

            "youtube": "https://www.youtube.com/watch?v=6iF8Xb7Z3wQ",
            "docs": "https://docs.python.org/3/tutorial/controlflow.html",
            "practice_link": "https://www.w3schools.com/python/python_for_loops.asp"
        },

        "functions": {
            "title": "Functions",
            "definition": "Functions are reusable blocks of code.",

            "example": """def greet():
    print("Hello")

greet()""",

            "output": "Hello",

            "practice": "Create a function that prints your name.",

            "youtube": "https://www.youtube.com/watch?v=9Os0o3wzS_I",
            "docs": "https://docs.python.org/3/tutorial/controlflow.html#defining-functions",
            "practice_link": "https://www.w3schools.com/python/python_functions.asp"
        },

        "lists": {
            "title": "Lists",
            "definition": "Lists store multiple values in a single variable.",

            "example": """fruits = ["Apple", "Banana", "Mango"]

print(fruits)""",

            "output": "['Apple', 'Banana', 'Mango']",

            "practice": "Create a list of 5 subjects.",

            "youtube": "https://www.youtube.com/watch?v=ohCDWZgNIU0",
            "docs": "https://docs.python.org/3/tutorial/datastructures.html",
            "practice_link": "https://www.w3schools.com/python/python_lists.asp"
        },

        "dictionaries": {
            "title": "Dictionaries",
            "definition": "Dictionaries store data in key-value pairs.",

            "example": """student = {
    "name": "Chandrika",
    "age": 20
}

print(student["name"])""",

            "output": "Chandrika",

            "practice": "Create a dictionary with name and age.",

            "youtube": "https://www.youtube.com/watch?v=daefaLgNkw0",
            "docs": "https://docs.python.org/3/tutorial/datastructures.html#dictionaries",
            "practice_link": "https://www.w3schools.com/python/python_dictionaries.asp"
        },

        "oop": {
            "title": "Object Oriented Programming",

            "definition": "OOP is a programming paradigm based on classes and objects.",

            "example": """class Student:

    def __init__(self,name):
        self.name = name

s1 = Student("Chandrika")

print(s1.name)""",

            "output": "Chandrika",

            "practice": "Create a class called Car with a brand attribute.",

            "youtube": "https://www.youtube.com/watch?v=Ej_02ICOIgs",
            "docs": "https://docs.python.org/3/tutorial/classes.html",
            "practice_link": "https://www.programiz.com/python-programming/object-oriented-programming"
        }
    }
}