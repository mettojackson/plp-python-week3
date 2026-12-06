# Week 3 Assignment - Part A: Grade Reporter

# Given list of scores (do not change these numbers)
scores = [72, 45, 90, 61, 38]

# Initialise counters and total
passed = 0
failed = 0
total = 0

# Go through each score and determine the grade
for score in scores:

    if score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 50:
        grade = "C"
    else:
        grade = "F"

    # Display each score and its grade
    print(f"Score: {score} - Grade: {grade}")

    # Count learners who passed and failed
    if score >= 50:
        passed += 1
    else:
        failed += 1

    # Add each score to the total
    total += score

# Calculate the average score
average = total / len(scores)

# Display the final results
print("\n----- CLASS REPORT -----")
print(f"Number of learners who passed: {passed}")
print(f"Number of learners who failed: {failed}")
print(f"Average score: {round(average, 1)}")