def count_passing_students(baho: list[int], passingGrade: int) -> int:
    count = 0
    for ball in baho:
        if ball >= passingGrade:
            count += 1
    return count
baho = [45, 60, 75, 30, 90]
passingGrade = 60

print(count_passing_students(baho, passingGrade))

