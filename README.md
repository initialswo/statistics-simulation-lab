# Statistics Simulation Lab

**Exploring probability, statistical inference, and uncertainty through Python simulations.**

Statistics Simulation Lab is a collection of computational experiments designed to develop intuition for fundamental concepts in probability and statistics.

Each module investigates a statistical question by generating simulated data, analyzing the results, and visualizing the underlying patterns.

The goal is to connect mathematical theory with observable results while developing practical skills in Python, statistical computing, and data analysis.

---

## Modules

| Module | Description |
|---|---|
| [01 — Coin Flip Simulation](coin-flip-simulation/README.md) | Explores experimental probability, running proportions, streaks, and the law of large numbers. |
| [02 — Dice Simulation](dice-simulation/README.md) | Compares uniform and non-uniform probability distributions, theoretical frequencies, and expected values. |
| [03 — Sampling Distribution](sampling-distribution-simulation/README.md) | Investigates how sample size affects the distribution and standard error of sample means. |
| [04 — Central Limit Theorem](central-limit-theorem-simulation/README.md) | Demonstrates how sampling distributions approach normality when sampling from a skewed population. |
| [05 — Confidence Intervals](confidence-interval-simulation/README.md) | Investigates confidence interval coverage using repeated random sampling. |
| [06 — Hypothesis Testing](hypothesis-testing-simulation/README.md) | Examines p-values, significance levels, rejection regions, and Type I errors. |
| [07 — Linear Regression](linear-regression-simulation/README.md) | Explores how random noise and sample size affect OLS regression estimates, goodness of fit, and estimation precision. |

Each module contains a Python simulation, supporting visualizations, and a README explaining its methodology, results, and statistical interpretation.

---

## Example Visualization

The Linear Regression module investigates how accurately an ordinary least squares model recovers an underlying linear relationship from noisy observations.

![Linear Regression Scatterplot](linear-regression-simulation/figures/regression_scatterplot.png)

The figure compares simulated observations with the fitted regression line and the true underlying relationship.

Additional figures and detailed explanations are available in the individual module READMEs.

---

## Technologies Used

- **Python** — Simulation and numerical computation
- **NumPy** — Array operations and random number generation
- **SciPy** — Statistical distributions, critical values, and linear regression
- **Matplotlib** — Data visualization
- **Git and GitHub** — Version control and project documentation

---

## Running the Simulations

Clone the repository:

```bash
git clone https://github.com/initialswo/statistics-simulation-lab.git
cd statistics-simulation-lab
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Each simulation can be executed independently.

For example, run the Coin Flip Simulation:

```bash
python coin-flip-simulation/coin_flip_simulation.py
```

Or run the Linear Regression Simulation:

```bash
python linear-regression-simulation/linear_regression_simulation.py
```

The simulations print numerical results to the terminal and generate figures in their respective `figures` directories.

Fixed random seeds are used to make the experiments reproducible.

---

## Project Goals

This project was created to strengthen my understanding of statistics through computational experimentation.

The primary goals are to:

- Develop intuition for probability, randomness, and statistical inference.
- Connect theoretical statistical concepts with simulated results.
- Investigate how sample size and variability affect statistical estimates.
- Practice numerical computation and data visualization with Python.
- Improve my ability to interpret and communicate statistical findings.
- Develop readable, reproducible, and well-documented scientific code.

Rather than treating statistical formulas as isolated calculations, the simulations demonstrate how these concepts behave across repeated random experiments.

---

## Project Development

Statistics Simulation Lab is a self-directed educational project.

The modules progress from introductory probability experiments to more advanced topics involving statistical inference and linear regression.

The project emphasizes statistical correctness, clear explanations, and reproducible computational experiments.

Future extensions may explore additional applications of Monte Carlo simulation and uncertainty modeling.