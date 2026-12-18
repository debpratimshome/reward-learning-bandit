# Learning from Rewards: A Two-Armed Bandit Experiment

How does a mind decide between what it knows works and what *might* work better?

This project studies that question with the **two-armed bandit task**, a classic paradigm in decision-making research. It goes from a human experiment to a **computational learning model**, then **fits the model to human behaviour** to describe a learning style in numbers.

![Fitted model](fitted_model.png)

## The task

The player chooses between two slot machines, **A** and **B**, for 50 rounds.

- One machine pays out **70%** of the time, the other **30%**.
- Which machine is the good one is randomised at the start, so even the experimenter does not know.
- The only way to find out is by trying.

The task captures the **exploration-exploitation dilemma**: keep picking the option that seems best (exploit), or keep testing the other one in case you are wrong (explore)?

## Part 1: Human behaviour

**Participant:** 1 (the author, pilot run)
**Final score:** 31 / 50 (random choice would score about 25; always picking the good machine about 35)

The 50 rounds were split into 5 blocks of 10, and the proportion of good-machine choices was calculated for each block.

![Learning curve](learning_curve.png)

| Rounds | Picked the good machine |
|--------|-------------------------|
| 1-10   | 50% |
| 11-20  | 70% |
| 21-30  | 60% |
| 31-40  | 70% |
| 41-50  | 70% |

Choices started at chance (50%), rose to about 70%, and then **levelled off instead of reaching 100%**. Even after the good machine was identified, the bad one was still chosen about 3 times in 10. This resembles **probability matching**, a well-documented pattern where people choose an option at roughly the rate it pays off, even though always choosing the best option would earn more.

## Part 2: A computational learning model

The model learns with the **Rescorla-Wagner rule**:

```
new value = old value + alpha * (reward - old value)
```

The term `(reward - old value)` is the **prediction error**: how surprised the learner is by the outcome. Activity in dopamine neurons has been found to track reward prediction errors, which links this simple equation to the brain.

The model has two parameters:

| Parameter | Meaning |
|-----------|---------|
| **alpha** (learning rate) | How strongly one outcome changes the model's belief |
| **epsilon** (exploration rate) | How often the model picks a machine at random instead of the one it believes is best |

Each simulation was averaged over 1000 simulated players to remove noise.

With default values (alpha = 0.3, epsilon = 0.1), the model learned faster and settled at about **90%**, much higher than the human.

![Human vs model](human_vs_model.png)

## Part 3: Fitting the model to human behaviour

To find the model that behaves most like the human, 30 parameter combinations were tested (5 alpha values × 6 epsilon values). For each one, the squared difference between the model's learning curve and the human curve was calculated, and the combination with the smallest error was chosen.

**Best fit: alpha = 0.1, epsilon = 0.6**

The fitted model reproduces the human curve closely, including the plateau at around 70%.

**Interpretation:** The human player behaves like a learner that updates beliefs **slowly** and **explores a lot**. Because random exploration picks each machine half the time, an epsilon of 0.6 means about 30% of choices go to the worse machine, which matches the observed plateau.

## Limitations

- **One participant, 50 trials.** This is a pilot. Across repeated runs, the best epsilon stays around 0.6, but the best alpha changes, so this amount of data can estimate *how much* someone explores more reliably than *how fast* they learn.
- **Curve-based fitting.** The model was fitted to block averages. The standard method in the field is **maximum likelihood estimation** on every single choice, which uses much more of the information in the data.
- **Simple exploration rule.** Epsilon-greedy explores completely at random. A **softmax** rule, where exploration depends on how close the two options seem, is generally a better description of human choices.
- **Coarse parameter grid.** Only 30 combinations were tested.

## Next steps

- [ ] Collect data from more participants and compare individual learning styles
- [ ] Replace epsilon-greedy with a softmax choice rule
- [ ] Fit parameters with maximum likelihood estimation (`scipy.optimize`)
- [ ] Add a **reversal**: swap the good and bad machines halfway and measure how quickly people adapt

## Files

| File | What it does |
|------|--------------|
| `bandit.py` | The game: runs 50 rounds and saves choices and rewards to CSV |
| `analyse_bandit.py` | Calculates and plots the human learning curve |
| `model.py` | Rescorla-Wagner learning model, simulated over 1000 players and compared with the human |
| `fit.py` | Grid search to find the model parameters that best match the human |
| `bandit_1.csv` | Raw data from the pilot run |

## How to run

```
python bandit.py           # play the game
python analyse_bandit.py   # plot your learning curve (change the file name if needed)
python model.py            # compare yourself with the model
python fit.py              # fit the model to your behaviour
```

Requires Python 3 and matplotlib (`pip install matplotlib`).

## References

- Rescorla, R. A., & Wagner, A. R. (1972). A theory of Pavlovian conditioning: Variations in the effectiveness of reinforcement and nonreinforcement. In A. H. Black & W. F. Prokasy (Eds.), *Classical Conditioning II: Current Research and Theory* (pp. 64-99). Appleton-Century-Crofts.
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science, 275*(5306), 1593-1599.
- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press.
