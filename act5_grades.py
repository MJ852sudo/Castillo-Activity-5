scores = []

for i in range(5):
    score = float(input("Enter quiz score: "))
    scores.append(score)

scores.sort()

highest = scores[-1]
lowest = scores[0]
average = sum(scores) / len(scores)

print("\nGrade List Analyzer")
print("Highest Score:", highest)
print("Lowest Score:", lowest)
print("Average Score:", round(average, 1))