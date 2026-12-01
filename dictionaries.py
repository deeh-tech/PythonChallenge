#my_profile
my_profile = {
    "name": "Damaris Jebet",
    "age": 24,
    "city": "Nairobi",
    "favorite_hobby": "reading novels",
    "language": "Python",
    "goal": "I want to build scalable web applications and cloud automation scripts with Python."
}

print("My Profile")
for key, value in my_profile.items():
    print(f"{key}: {value}")

my_profile["age"] += 1
print(f"Updated Age: {my_profile['age']}")


my_scores = {
    "student": "Damaris",
    "grades": {
        "Control Systems": 92,
        "Networking": 89,
        "Python ": 95,
        "Telecommunications": 87
    }
}


print("\nMy Scores")
for subject, score in my_scores["grades"].items():
    print(f"{subject}: {score}")

print("\nHighest scoring subject: Python Programming (95)")


