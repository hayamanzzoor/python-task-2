def total_marks(*marks):
    if not marks:
        return (0, 0, 0)
    total = sum(marks)
    count = len(marks)
    return (total, count, total / count)

print(total_marks(80, 70, 90))
print(total_marks(65))
print(total_marks())