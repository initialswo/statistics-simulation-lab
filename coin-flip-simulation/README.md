# Coin Flip Simulation

## Question

How does the proportion of heads change as the number of coin flips increases?

## Concepts Practiced

This simulation demonstrates:

- Random simulation
- Experimental probability
- Theoretical probability
- Sample size effects
- Running proportions
- Law of large numbers
- Streak analysis
- Data visualization with line graphs

## Method

I simulated fair coin flips using Python.

The program generates one sequence of 10,000 coin flips and compares the results after different numbers of flips:

- 10 flips
- 100 flips
- 1,000 flips
- 10,000 flips

For each sample size, the program counts the number of heads and tails, then calculates the proportion of heads.

The program also tracks the running proportion of heads after each flip. This shows how the proportion changes as the sample size increases.

Finally, the program measures the longest streaks of heads and tails to show that long streaks can occur naturally even when a coin is fair.

## Visualizations

The full running-proportion graph shows how the proportion of heads changes over 10,000 flips, illustrating its long-run stabilization around the theoretical probability of 0.5.

![Running Proportion of Heads](figures/coin_flip_running_proportion_full.png)

The first-100-flips graph shows the early fluctuations more clearly, illustrating how the running proportion can change substantially when the sample size is small.

![Running Proportion of Heads: First 100 Flips](figures/coin_flip_running_proportion_first_100.png)

## Results

The simulated proportion of heads fluctuated considerably in small samples. As the number of flips increased, the proportion generally became more stable around the theoretical probability of 0.5.

The running-proportion graphs illustrated how fluctuations are more pronounced with small sample sizes and become less pronounced as the number of flips increases.

The streak analysis showed that consecutive runs of heads or tails can occur naturally, even when the coin is fair.

## What I Learned

This simulation illustrates the law of large numbers. Although individual outcomes are random, the running proportion of heads tends to converge toward the theoretical probability of 0.5 as the number of flips increases.

A fair random process does not necessarily appear balanced in small samples. Short-term randomness can produce surprising results, while long-run proportions become increasingly stable.