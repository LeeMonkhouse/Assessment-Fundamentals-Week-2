
#####
#
# COPY YOUR CODE FROM LEVEL 2 BELOW
#
#####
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
#####
#
# COPY YOUR CODE FROM LEVEL 2 ABOVE
#
#####


class Question:
    '''Question class'''

    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:
    '''Quiz class'''

    def __init__(self, questions: list, name: str, typ: str):
        self.questions = questions
        self.name = name
        self.typ = typ


class Marking:
    '''Marking class'''

    def __init__(self, quiz: Quiz) -> None:
        self._quiz = quiz

    def mark(self) -> int:
        '''Find the mark for the quiz'''
        points = 0
        if not self._quiz.questions:
            return (0)
        for question in self._quiz.questions:
            if question.chosen_answer == question.correct_answer:
                points += 1
        return (points / len(self._quiz.questions)) * 100

    def generate_assessment(self) -> Assessment:
        '''Make an assessment based on a quiz'''
        if self._quiz.typ == "multiple-choice":
            return MultipleChoiceAssessment(self._quiz.name, self.mark())
        if self._quiz.typ == "technical":
            return TechnicalAssessment(self._quiz.name, self.mark())
        if self._quiz.typ == "presentation":
            return PresentationAssessment(self._quiz.name, self.mark())


if __name__ == "__main__":
    # Example questions and quiz
    test_questions = [
        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
    ]
    test_quiz = Quiz(test_questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code
