# Project 69: Entrepreneur Pitch Scores

# 1. Generate/Input Integer Scores
scores = [ 64, 80, 75,90,] 

# Compute total, average, min, max
total= sum(scores)
average= total/ len(scores)
minimum = min(scores)
maximum = max(scores)

print(f"Total Score: {total}")  
print(f"Average Score: {average:.2f}") 
print(f"Minimum Score: {minimum}")
print(f"Maximum Score: {maximum}\n")

# 2. Boolean Threshold

threshold = 130
if average > threshold and maximum > 90:  # compound boolean
    print("Above Standard")
else:
    print("Below Standard")
print()

# 3. Lists: Add, Remove, Sort

scores_list = scores.copy()
print("Original List:", scores_list)

# Add a new score
scores_list.append(95)

# Remove a score below 65
scores_list = [s for s in scores_list if s >= 65]

# Sort list
scores_list.sort()
print("Modified & Sorted List:", scores_list, "\n")


# 4. Arrays: Fixed-size Numeric Subset

import array

scores_array = array.array('i', scores[:4])  # first 4 scores
array_sum = sum(scores_array)
print("Array Scores:", scores_array.tolist())
print("Array Sum:", array_sum)
print("List Sum (same subset):", sum(scores[:4]), "\n")


# 5. Dictionaries: Records of Scores
records = [
    {"id": 1, "name": "Alice", "value": 92},
    {"id": 2, "name": "Anitha", "value": 88},
    {"id": 3, "name": "Ganza", "value": 72},
]

print("Original Records:", records)

# Update a record (change Alice's score)
for rec in records:
    if rec["name"] == "Alice":
        rec["value"] = 90

# Delete a record (Ganza)
records = [rec for rec in records if rec["name"] != "Ganza"]

# Total value of remaining records
total_values = sum(rec["value"] for rec in records)
print("Updated Records:", records)
print(f"Total of Values after Update/Delete: {total_values}")
