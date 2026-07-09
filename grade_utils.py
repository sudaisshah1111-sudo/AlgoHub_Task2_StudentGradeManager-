def grade_letter(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def class_average(students):
    if not students:
        return 0
    total = sum(s.average() for s in students)
    return total / len(students)