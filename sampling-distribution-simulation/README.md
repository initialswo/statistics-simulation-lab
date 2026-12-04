# Sampling Distribution Simulation

## Question

How does the distribution of sample means change as the sample size increases?

This simulation explores what happens when we repeatedly take samples from the same random process. In this case, each sample is made by rolling a fair six-sided die multiple times and calculating the sample mean.

## Method

I simulated repeated samples of die rolls using Python.

For each sample size, the program:

1. Rolls a fair six-sided die multiple times.
2. Calculates the mean of that sample.
3. Repeats the process 1,000 times.
4. Summarizes the sample means, including their average, range, and standard deviation.
5. Calculates the theoretical standard error for comparison.
6. Creates a histogram showing the distribution of sample means.

The sample sizes tested were: 2, 5, 10, 30, and 100.

The theoretical mean of one fair six-sided die is:

**μ = (1 + 2 + 3 + 4 + 5 + 6) / 6 = 3.5**

The population standard deviation is:

**σ = √(35/12) ≈ 1.708**

The theoretical standard error of the sample mean is:

**SE = σ / √n**

This formula predicts how the variability of sample means decreases as the sample size increases.

The program uses a fixed random seed of 42 to make the simulation results reproducible.

## Results

As the sample size increased, the sample means became more concentrated around the theoretical population mean of 3.5.

Small sample sizes produced sample means with a wider range. Larger sample sizes produced sample means that varied less from sample to sample.

The average of the simulated sample means remained close to 3.5 for every sample size.

The following results were obtained from 1,000 simulated samples per sample size:

| Sample Size | Average Sample Mean | Simulated SD | Theoretical SE |
|---|---:|---:|---:|
| 2 | 3.543 | 1.232 | 1.208 |
| 5 | 3.549 | 0.754 | 0.764 |
| 10 | 3.507 | 0.552 | 0.540 |
| 30 | 3.496 | 0.315 | 0.312 |
| 100 | 3.503 | 0.171 | 0.171 |


The simulated standard deviations closely matched their theoretical standard errors.

For example, increasing the sample size from 2 to 100 reduced the theoretical standard error from approximately 1.208 to 0.171.

This demonstrates that larger samples produce less variable estimates of the population mean.

The histograms illustrate this behavior visually. Each histogram uses the same x-axis range from 1 to 6, allowing the spread of the sampling distributions to be compared directly.

The y-axis represents the proportion of simulated sample means falling within each histogram bin.

## What I Learned

This simulation demonstrates the concept of a sampling distribution.

A sampling distribution is the probability distribution of a statistic, such as a sample mean, across repeated samples from the same population.

The simulation showed that larger samples tend to produce more stable sample means. Although individual die rolls are random, the averages calculated from larger samples tend to vary less around the population mean.

The results also demonstrate the relationship between sample size and standard error. As sample size increases, the standard error decreases proportionally to the inverse square root of the sample size.

This connects to the law of large numbers and the central limit theorem. The law of large numbers describes how sample averages converge toward the population mean as sample size increases, while the central limit theorem describes how the distribution of standardized sample means approaches a normal distribution under appropriate conditions.

Comparing the simulated standard deviations with theoretical standard errors helped verify the mathematical relationship between sample size and sampling variability.

## Files

- `sampling_distribution.py`
- `figures/`

## Figures

The program saves a histogram for each sample size.

Each histogram displays the distribution of 1,000 simulated sample means, with a dashed vertical line indicating the true population mean of 3.5.

### Sample Size: 2

![Sampling Distribution n=2](figures/sample_means_n_2.png)

### Sample Size: 5

![Sampling Distribution n=5](figures/sample_means_n_5.png)

### Sample Size: 10

![Sampling Distribution n=10](figures/sample_means_n_10.png)

### Sample Size: 30

![Sampling Distribution n=30](figures/sample_means_n_30.png)

### Sample Size: 100

![Sampling Distribution n=100](figures/sample_means_n_100.png)

As the sample size increases, the histograms become more concentrated around 3.5, illustrating the reduction in sampling variability.