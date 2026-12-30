"""Use nested loops to print a 2 by 3 grid."""

for row in range(2):
    for column in range(3):
        print("(", row, ",", column, ")", end=" ")
    print()
