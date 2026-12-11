from database import get_students


# This function calculates student statistics.
def calculate_statistics():

    students = get_students()

    if not students:
        return None

    weights = [student[3] for student in students]
    heights = [student[4] for student in students]
    bmis = [student[6] for student in students]

    statistics = {
        "average_weight": round(sum(weights) / len(weights), 2),
        "maximum_weight": max(weights),
        "minimum_weight": min(weights),

        "average_height": round(sum(heights) / len(heights), 2),
        "maximum_height": max(heights),
        "minimum_height": min(heights),

        "average_bmi": round(sum(bmis) / len(bmis), 2),
        "maximum_bmi": max(bmis),
        "minimum_bmi": min(bmis)
    }

    return statistics