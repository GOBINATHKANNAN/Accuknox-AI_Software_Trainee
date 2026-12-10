import requests
import matplotlib.pyplot as plt

url = "http://localhost:8000/scores.json"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()
names = []
scores = []
for student in data:
    name = student["name"]
    score = student["score"]
    names.append(name)
    scores.append(score)
    print("Name:", name)
    print("Score:", score)
    print("-" * 30)

if len(scores) > 0:
    average = sum(scores) / len(scores)
    print("Average Score:", average)
    plt.bar(names, scores, label="Student Scores")
    plt.axhline(
        y=average,
        linestyle="--",
        label=f"Average: {average}"
    )
    plt.title("Student Scores Analysis")
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.legend()
    plt.savefig("chart.png")
    plt.show()
else:
    print("No student scores available.")