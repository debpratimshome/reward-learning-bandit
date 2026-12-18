import random
import csv

def main():
    pid = input("Participant ID: ")
    n_trials = 50

    # secretly decide which machine is the good one
    p = [0.7, 0.3]
    random.shuffle(p)
    probs = {"a": p[0], "b": p[1]}

    score = 0
    with open(f"bandit_{pid}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["participant", "trial", "choice", "reward", "prob_a", "prob_b"])

        for trial in range(1, n_trials + 1):
            choice = ""
            while choice not in probs:
                choice = input(f"\n[Round {trial}/{n_trials}] Pick a machine (a/b): ").strip().lower()

            reward = 1 if random.random() < probs[choice] else 0
            score += reward
            print("WIN +1" if reward else "nothing...", f"| Score: {score}")

            writer.writerow([pid, trial, choice, reward, probs["a"], probs["b"]])

    print(f"\nDone! Final score: {score}/{n_trials}")

main()