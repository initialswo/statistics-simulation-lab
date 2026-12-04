# Dice Simulation

## Question

What happens when we simulate rolling dice many times, and how do the results compare to theoretical probability?

## Overview

This module explores two related simulations:

1. Rolling one fair six-sided die
2. Rolling two fair six-sided dice and adding the results

The goal is to compare experimental results from Python simulations with the theoretical probabilities we expect from probability rules.

## Concepts Practiced

This simulation demonstrates:

- Random simulation
- Frequency counts
- Experimental probability
- Theoretical probability
- Sample size effects
- Uniform distributions
- Non-uniform distributions
- Expected value
- Data visualization with bar charts

## Method

The program uses Python to simulate repeated dice rolls.

For the one-die simulation, the program generates 10,000 rolls of a fair six-sided die and counts how often each side appears.

It compares the results after different numbers of rolls:

- 10 rolls
- 100 rolls
- 1,000 rolls
- 10,000 rolls

These samples are taken from the same sequence of 10,000 rolls, allowing us to observe how the proportions change as the sample size increases.

For the two-dice simulation, the program independently rolls two fair six-sided dice 10,000 times, adds the results of each pair, and counts how often each possible sum appears.

The program calculates simulated averages and compares them with theoretical expected values. It also generates frequency charts comparing observed counts with theoretically expected counts.

A fixed random seed is used to make the results reproducible.

## One Die Simulation

For one fair six-sided die, each side has the same theoretical probability:

**P(each side) = 1/6 ≈ 0.167**

Over many rolls, each side should appear approximately one-sixth of the time.

In small samples, the proportions may vary noticeably. For example, after only 10 rolls, one side may appear much more often than another just by chance.

As the number of rolls increases, the observed proportions tend to stabilize around their theoretical probabilities.

## One Die Frequency Chart

The one-die bar chart shows how often each side appeared in a 10,000-roll simulation.

The blue bars represent simulated frequency counts, while the dashed red line represents the theoretically expected count for each side.

For 10,000 rolls, the expected count per side is:

**10,000 × (1/6) ≈ 1,666.67**

The simulated counts fluctuate around this expected value, illustrating the approximately uniform frequency distribution produced by repeated rolls of a fair die.

![One Die Frequency Chart](figures/one_die_frequencies.png)

## Two Dice Simulation

When rolling two dice and adding the results, the possible sums are:

2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12

Unlike the one-die simulation, these sums are not equally likely.

For example:

**2 can only happen one way:**

1 + 1

**7 can happen six ways:**

- 1 + 6
- 2 + 5
- 3 + 4
- 4 + 3
- 5 + 2
- 6 + 1

**12 can only happen one way:**

6 + 6

There are 36 equally likely ordered outcomes when rolling two fair six-sided dice.

Because 7 can occur in six different ways, it has the highest theoretical probability:

**P(sum = 7) = 6/36 ≈ 0.167**

By comparison:

**P(sum = 2) = P(sum = 12) = 1/36 ≈ 0.028**

## Two Dice Sum Frequency Chart

The two-dice bar chart shows how often each sum appeared in a 10,000-roll simulation.

The blue bars represent simulated frequency counts, while the dashed red line and markers represent the theoretically expected counts for each sum.

The theoretical distribution rises toward 7 and then falls symmetrically, reflecting the number of combinations that produce each sum.

The simulated results closely follow this pattern, demonstrating that the sums of two fair dice are not uniformly distributed.

![Two Dice Sum Frequency Chart](figures/two_dice_sum_frequencies.png)

## Expected Value

The expected value of one fair die is:

**E[X] = (1 + 2 + 3 + 4 + 5 + 6) / 6 = 3.5**

Over many rolls, the average outcome should approach 3.5.

Since the expected value of each die is 3.5, the expected value of their sum is:

**E[X + Y] = 3.5 + 3.5 = 7.0**

The simulation calculates the average one-die roll and the average two-dice sum, then compares them with these theoretical expected values.

## Results

Using a fixed random seed of 42, the simulation produced the following averages:

| Statistic | Simulated Average | Theoretical Expected Value |
|---|---:|---:|
| One die | 3.5408 | 3.5000 |
| Two dice | 6.9658 | 7.0000 |

The one-die simulation showed that the observed proportions generally became more stable around 1/6 as the sample size increased.

The two-dice simulation showed that sums were not equally likely. The sum 7 appeared most often, while 2 and 12 appeared least often.

Both frequency charts demonstrated close agreement between simulated counts and theoretical expectations.

The simulated averages were also close to their theoretical expected values.

## What I Learned

This simulation demonstrates the difference between uniform and non-uniform probability distributions.

Rolling one fair die produces a uniform theoretical distribution because each side has the same probability. Rolling two dice and adding their results produces a non-uniform distribution because some sums can occur in more ways than others.

The simulation also illustrates how experimental results tend to become more stable as the number of trials increases. This connects to the law of large numbers: over many repeated trials, observed proportions and sample averages tend to approach their theoretical probabilities and expected values.

Comparing simulated frequencies with theoretical expectations helps demonstrate how probability rules describe the long-run behavior of random experiments.