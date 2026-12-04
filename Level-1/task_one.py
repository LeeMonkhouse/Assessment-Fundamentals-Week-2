'''Task one'''
from datetime import date


class Trainee():
    '''Trainee class'''

    def __init__(self, name: str, email: str, date_of_birth: date) -> None:
        self.name = name
        self.email = email
        self.date_of_birth = date_of_birth
        self.assessments: list[Assessment] = []

    def get_age(self) -> int:
        '''Get trainee age'''
        today = date.today()
        return today.year - self.date_of_birth.year - \
            ((today.month, today.day) <
             (self.date_of_birth.month, self.date_of_birth.day))

    def add_assessment(self, new_assessment: Assessment) -> None:
        '''Add an assessment to list'''
        if not isinstance(new_assessment, Assessment):
            raise TypeError("Not a kind of assessment!")
        self.assessments.append(new_assessment)

    def get_assessment(self, name_of_assessment: str) -> Assessment:
        '''Get a specific assessment by name'''
        return next((assess for assess in self.assessments
                     if assess.name == name_of_assessment), None)


class Assessment():
    '''Assessment class'''

    def __init__(self, name: str, type: str, score: float):
        self.name = name
        if type not in ["multiple-choice", "technical", "presentation"]:
            raise ValueError("Not a valid type!")
        self.type = type
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0-100!")
        self.score = score


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(Assessment(
        "Python Basics", "multiple-choice", 90.1))
    trainee.add_assessment(Assessment(
        "Python Data Structures", "technical", 67.4))
    trainee.add_assessment(Assessment("Python OOP", "multiple-choice", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))
