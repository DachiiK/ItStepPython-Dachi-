scores = []

scores.append(45)
scores.append(88)
scores.append(92)
scores.append(60)
scores.append(75)

scores.remove(45)

average = sum(scores) / len(scores)
print("Average:", average)
print("Highest:", max(scores))
print("Lowest:", min(scores))

scores.sort()
print("Sorted:", scores)

passed_scores = [score for score in scores if score >= 60]
print("Passed:", passed_scores)
