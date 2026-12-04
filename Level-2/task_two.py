from datetime import date


#####
#
# COPY YOUR CODE FROM LEVEL 1 BELOW
#
#####
class Trainee():
    def __init__(self, name: str, email: str, date_of_birth: date) -> None:
        self.name = name
        self.email = email
        self.date_of_birth = date_of_birth
        self.assessments: list[Assessment] = []

    def get_age(self) -> int:
        today = date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))

    def add_assessment(self, new_assessment: Assessment) -> None:
        if not isinstance(new_assessment, Assessment):
            raise TypeError("Not a kind of assessment!")
        self.assessments.append(new_assessment)

    def get_assessment(self, name_of_assessment: str) -> Assessment:
        return next((assess for assess in self.assessments if assess.name == name_of_assessment), None)

    def get_assessment_of_type(self, typ: str):
        if typ not in ["multiple-choice", "technical", "presentation"]:
            raise ValueError("Not a valid type!")
        typ_match = {
            "multiple-choice": MultipleChoiceAssessment,
            "technical": TechnicalAssessment,
            "presentation": PresentationAssessment
        }

        return [assess for assess in self.assessments if isinstance(assess, typ_match[typ])]


class Assessment():
    def __init__(self, name: str, score: float):
        self.name = name
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0-100!")
        self.score = score
    #####
    #
    # COPY YOUR CODE FROM LEVEL 1 ABOVE
    #
    #####


class MultipleChoiceAssessment(Assessment):
    def calculate_score(self):
        return self.score * (70 / 100)


class TechnicalAssessment(Assessment):
    def calculate_score(self):
        return self.score


class PresentationAssessment(Assessment):
    def calculate_score(self):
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
