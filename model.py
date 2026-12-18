import random
import matplotlib.pyplot as plt

def play(alpha, epsilon, n_trials=50):
    probs = {"a": 0.7, "b": 0.3}      # a is the good machine
    value = {"a": 0.5, "b": 0.5}      # the model's beliefs, starting unsure
    choices = []
    for t in range(n_trials):
        # explore randomly, or pick whichever machine it believes is better
        if random.random() < epsilon or value["a"] == value["b"]:
            choice = random.choice(["a", "b"])
        else:
            choice = max(value, key=value.get)

        reward = 1 if random.random() < probs[choice] else 0

        # the learning rule: update belief by the prediction error
        value[choice] += alpha * (reward - value[choice])

        choices.append(1 if choice == "a" else 0)
    return choices


# run 1000 simulated players and average them
n_agents = 1000
totals = [0, 0, 0, 0, 0]
for _ in range(n_agents):
    ch = play(alpha=0.3, epsilon=0.1)
    for b in range(5):
        totals[b] += sum(ch[b * 10:(b + 1) * 10])

model_curve = [t / n_agents * 10 for t in totals]
my_curve = [50, 70, 60, 70, 70]       # your real results

labels = ["1-10", "11-20", "21-30", "31-40", "41-50"]
plt.plot(labels, my_curve, marker="o", label="Me")
plt.plot(labels, model_curve, marker="o", label="Model")
plt.ylim(0, 100)
plt.xlabel("Rounds")
plt.ylabel("% picked the good machine")
plt.title("Human vs learning model")
plt.legend()
plt.savefig("human_vs_model.png")
plt.show()