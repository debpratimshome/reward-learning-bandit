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

def model_curve(alpha, epsilon, n_agents=500):
    totals = [0, 0, 0, 0, 0]
    for _ in range(n_agents):
        ch = play(alpha, epsilon)
        for b in range(5):
            totals[b] += sum(ch[b * 10:(b + 1) * 10])
    return [t / n_agents * 10 for t in totals]


my_curve = [50, 70, 60, 70, 70]
best = None

for alpha in [0.1, 0.2, 0.3, 0.5, 0.8]:
    for epsilon in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
        curve = model_curve(alpha, epsilon)
        error = sum((m - h) ** 2 for m, h in zip(curve, my_curve))
        if best is None or error < best[0]:
            best = (error, alpha, epsilon, curve)

error, alpha, epsilon, curve = best
print(f"Best fit: alpha = {alpha}, epsilon = {epsilon}")

labels = ["1-10", "11-20", "21-30", "31-40", "41-50"]
plt.plot(labels, my_curve, marker="o", label="Me")
plt.plot(labels, curve, marker="o", label=f"Model (alpha={alpha}, epsilon={epsilon})")
plt.ylim(0, 100)
plt.xlabel("Rounds")
plt.ylabel("% picked the good machine")
plt.title("Model fitted to my behaviour")
plt.legend()
plt.savefig("fitted_model.png")
plt.show()