import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

print("=" * 50)
print("FUZZY LOGIC JOB CANDIDATE EVALUATION SYSTEM")
print("=" * 50)
experience = ctrl.Antecedent(np.arange(0, 11, 1), 'experience')

skills = ctrl.Antecedent(np.arange(0, 101, 1), 'skills')

interview = ctrl.Antecedent(np.arange(0, 101, 1), 'interview')

suitability = ctrl.Consequent(np.arange(0, 101, 1), 'suitability')


experience['low'] = fuzz.trimf(experience.universe, [0, 0, 3])
experience['medium'] = fuzz.trimf(experience.universe, [2, 5, 8])
experience['high'] = fuzz.trimf(experience.universe, [6, 10, 10])

skills['low'] = fuzz.trimf(skills.universe, [0, 0, 40])
skills['medium'] = fuzz.trimf(skills.universe, [30, 55, 80])
skills['high'] = fuzz.trimf(skills.universe, [70, 100, 100])

interview['poor'] = fuzz.trimf(interview.universe, [0, 0, 40])
interview['average'] = fuzz.trimf(interview.universe, [30, 55, 80])
interview['excellent'] = fuzz.trimf(interview.universe, [70, 100, 100])

suitability['low'] = fuzz.trimf(suitability.universe, [0, 0, 40])
suitability['medium'] = fuzz.trimf(suitability.universe, [30, 55, 80])
suitability['high'] = fuzz.trimf(suitability.universe, [70, 100, 100])




rule1 = ctrl.Rule(
    experience['high'] & skills['high'] & interview['excellent'],
    suitability['high']
)

rule2 = ctrl.Rule(
    experience['medium'] & skills['high'],
    suitability['high']
)

rule3 = ctrl.Rule(
    experience['low'] & skills['low'],
    suitability['low']
)

rule4 = ctrl.Rule(
    interview['poor'],
    suitability['low']
)

rule5 = ctrl.Rule(
    skills['medium'] & interview['average'],
    suitability['medium']
)

rule6 = ctrl.Rule(
    experience['high'] & skills['medium'],
    suitability['medium']
)

rule7 = ctrl.Rule(
    skills['high'] & interview['excellent'],
    suitability['high']
)

rule8 = ctrl.Rule(
    experience['medium'] & skills['medium'] & interview['average'],
    suitability['medium']
)

rule9 = ctrl.Rule(
    experience['low'] & skills['high'] & interview['excellent'],
    suitability['medium']
)

rule10 = ctrl.Rule(
    experience['high'] & interview['poor'],
    suitability['medium']
)

candidate_ctrl = ctrl.ControlSystem([
    rule1,
    rule2,
    rule3,
    rule4,
    rule5,
    rule6,
    rule7,
    rule8,
    rule9,
    rule10

])
def evaluate_candidate(experience_value, skills_value, interview_value):
    candidate = ctrl.ControlSystemSimulation(candidate_ctrl)

    candidate.input['experience'] = experience_value
    candidate.input['skills'] = skills_value
    candidate.input['interview'] = interview_value

    candidate.compute()

    result = candidate.output['suitability']

    print("\n" + "=" * 40)
    print("Candidate Evaluation Result")
    print("=" * 40)
    print(f"Experience: {experience_value} years")
    print(f"Skills: {skills_value}/100")
    print(f"Interview: {interview_value}/100")
    print(f"Suitability score: {result:.2f}%")

    if result < 40:
        print("Final decision: Low suitability")
    elif result < 70:
        print("Final decision: Medium suitability")
    else:
        print("Final decision: High suitability")

    suitability.view(sim=candidate)
    plt.show()
    


while True:
    experience_input = float(input("Enter candidate experience in years (0-10): "))
    skills_input = float(input("Enter technical skills score (0-100): "))
    interview_input = float(input("Enter interview score (0-100): "))

    errors = []

    if not (0 <= experience_input <= 10):
        errors.append("Experience must be between 0 and 10.")

    if not (0 <= skills_input <= 100):
        errors.append("Skills score must be between 0 and 100.")

    if not (0 <= interview_input <= 100):
        errors.append("Interview score must be between 0 and 100.")

    if errors:
        print("\nInput errors:")
        for error in errors:
            print("- " + error)
    else:
        evaluate_candidate(experience_input, skills_input, interview_input)

    again = input("\nEvaluate another candidate? (yes/no): ").lower()

    if again != "yes":
        print("Program finished.")
        break




