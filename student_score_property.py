# Create a Student class with a name and a score. Use the @property decorator to create a getter for the score, and a @score.setter to ensure that any score assigned is between 0 and 100.

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        if 0 <= value <= 100:
            self.__score = value
        else:
            raise ValueError("Score must be between 0 and 100.")

name = input("Enter student name: ")
score = float(input("Enter student score: "))

student = Student(name, score)

print("Student Name:", student.name)
print("Student Score:", student.score)

new_score = float(input("Enter updated score: "))
student.score = new_score

print("Updated Score:", student.score)
