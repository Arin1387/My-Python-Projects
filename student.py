# This function calculates the BMI of a student.
def calculate_bmi(weight, height):

    height = height / 100

    bmi = weight / (height ** 2)

    return round(bmi, 2)

# This function checks if student information is valid.
def validate_student(name, family, weight, height, birth_year):

    if not name or not family:
        return False

    if weight <= 0 or height <= 0:
        return False

    if not 50 <= height <= 250:
        return False

    if not 2 <= weight <= 300:
        return False

    if not 1900 <= birth_year <= 2026:
        return False

    return True