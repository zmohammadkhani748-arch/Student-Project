
def Avg(grades):
    return sum(grades) / len(grades)


def max(grades):
    largest = grades[0]

    for grade in grades:
        if grade > largest:
            largest = grade

    return largest


def min(grades):
    smallest = grades[0]

    for grade in grades:
        if grade < smallest:
            smallest = grade

    return smallest
