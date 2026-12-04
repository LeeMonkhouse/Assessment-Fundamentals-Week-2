
'''Level two'''
from datetime import date


#####
#
# COPY YOUR CODE FROM LEVEL 1 BELOW
#
#####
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

    def get_assessment_of_type(self, typ: str):
        '''Find assessment based on type'''
        if typ not in ["multiple-choice", "technical", "presentation"]:
            raise ValueError("Not a valid type!")
        typ_match = {
            "multiple-choice": MultipleChoiceAssessment,
            "technical": TechnicalAssessment,
            "presentation": PresentationAssessment
        }

        return [assess for assess in self.assessments if isinstance(assess, typ_match[typ])]


class Assessment():
    '''Assessment abs class'''

    def __init__(self, name: str, score: float):
        self.name = name
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0-100!")
        self.score = score


class MultipleChoiceAssessment(Assessment):
    '''Multiple choice'''

    def calculate_score(self):
        '''70% of score'''
        return self.score * (70 / 100)


class TechnicalAssessment(Assessment):
    '''Technical assessment'''

    def calculate_score(self):
        '''100% of score'''
        return self.score


class PresentationAssessment(Assessment):
    '''Presentation Assessment'''

    def calculate_score(self):
        '''60% of score'''
        return self.score * (60 / 100)


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(MultipleChoiceAssessment(
        "Python Basics", 90.1))
    trainee.add_assessment(TechnicalAssessment(
        "Python Data Structures", 67.4))
    trainee.add_assessment(MultipleChoiceAssessment("Python OOP", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))
