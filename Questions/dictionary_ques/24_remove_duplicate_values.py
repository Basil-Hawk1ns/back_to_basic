'''Remove dictionary items that have duplicate values and print the result.
Keep the first key for each value.'''


scores = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 20}
unique_scores = {}
seen_values = set()

for key, value in scores.items():
    if value not in seen_values:
        unique_scores[key] = value
        seen_values.add(value)

print(unique_scores)
