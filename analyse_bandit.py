import csv
import matplotlib.pyplot as plt

choices = []
with open("bandit_1.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        good = "a" if float(row["prob_a"]) > float(row["prob_b"]) else "b"
        choices.append(1 if row["choice"] == good else 0)

blocks = []
for start in range(0, 50, 10):
    block = choices[start:start + 10]
    blocks.append(sum(block) * 10)
    print(f"Rounds {start + 1}-{start + 10}: picked good machine {sum(block)}/10")

plt.plot(["1-10", "11-20", "21-30", "31-40", "41-50"], blocks, marker="o")
plt.ylim(0, 100)
plt.xlabel("Rounds")
plt.ylabel("% picked the good machine")
plt.title("My learning curve")
plt.savefig("learning_curve.png")
plt.show()