# Starter list of student scores (including invalid test cases)
scores = [95, 82, 67, 50, 28, 105, -5, 74, 90, 60]

for score in scores:

    if score < 0 or score > 100:
        print(f"Score {score}: Error — Invalid score. Must be between 0 and 100.")
        continue  

    if score >= 90:
        grade = "A — Excellent!"
    elif score >= 75:
        grade = "B — Good job!"
    elif score >= 60:
        grade = "C — Pass"
    elif score >= 40:
        grade = "D — Below average"
    else:
        grade = "F — Fail"

    
    status = "Passed" if score >= 60 else "Failed"
    print(f"Score {score}: {grade} ({status})")
