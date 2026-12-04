# Central Limit Theorem Simulation

## Question

How does the distribution of sample means change as sample size increases?

This simulation explores the Central Limit Theorem (CLT) by repeatedly sampling from a strongly right-skewed population and examining how the distribution of sample means changes with sample size.

## Method

The simulation uses an exponential distribution, which is strongly right-skewed.

For this distribution, the scale parameter is 2.0, giving:

- Population mean: μ = 2.0
- Population standard deviation: σ = 2.0

The program compares four sample sizes:

- n = 1
- n = 5
- n = 30
- n = 100

For each sample size, the program:

1. Generates 20,000 independent random samples from the exponential distribution.
2. Calculates the mean of each sample.
3. Compares the empirical mean with the true population mean.
4. Compares the empirical standard deviation with the theoretical standard error.
5. Standardizes the sample means.
6. Calculates the proportions of standardized sample means falling within ±1, ±2, and ±3.
7. Creates histograms comparing the sampling distributions.

The theoretical standard error of the sample mean is:

**SE = σ / √n**

The sample means are standardized using:

**Z = (sample mean − population mean) / standard error**

Standardization centers the sampling distribution near zero and scales it to have a standard deviation near one.

The program also performs numerical validation and reproducibility checks. A fixed random seed of 42 ensures consistent simulation results.

## Results

### Sampling Distributions

As sample size increased, the distribution of sample means became more symmetric and concentrated around the population mean of 2.0.

For n = 1, each sample mean was simply one observation from the original exponential distribution, so the sampling distribution remained strongly right-skewed.

For n = 5, the sampling distribution became less skewed.

For n = 30 and n = 100, the distributions became increasingly symmetric and approximately normal.

The following results were obtained using 20,000 samples per sample size:

| Sample Size | Empirical Mean | Simulated SD | Theoretical SE |
|---|---:|---:|---:|
| 1 | 1.994 | 2.001 | 2.000 |
| 5 | 2.007 | 0.903 | 0.894 |
| 30 | 1.996 | 0.365 | 0.365 |
| 100 | 2.000 | 0.199 | 0.200 |

The empirical means remained close to 2.0 for every sample size.

Meanwhile, the standard deviation of the sample means decreased as sample size increased, closely matching the theoretical standard error.

This demonstrates that larger samples produce less variable estimates of the population mean.

### Sampling Distribution Visualization

The following figure compares the distributions of sample means for all four sample sizes.

The blue histograms represent simulated sample means, while the dashed red lines indicate the true population mean of 2.0.

![CLT Sampling Distributions](figures/central_limit_theorem_simulation_results.png)

Each histogram uses the same x-axis range to facilitate comparison. Some extreme observations fall outside the displayed range.

The figure illustrates how increasing sample size reduces the spread of the sampling distribution and produces an increasingly symmetric shape.

### Standardized Sampling Distributions

The program also standardizes the sample means to compare their distributions with the standard normal distribution.

For a standard normal distribution, approximately:

- 68.27% of values fall within ±1.
- 95.45% of values fall within ±2.
- 99.73% of values fall within ±3.

For n = 100, the simulation produced:

- 68.57% within ±1.
- 95.59% within ±2.
- 99.71% within ±3.

These results closely match the theoretical standard normal benchmarks.

However, standardization alone does not make a distribution normal. For n = 1, the standardized sample means remain strongly skewed despite having a mean near zero and standard deviation near one.

As sample size increases, the standardized sampling distributions become increasingly similar to the standard normal distribution.

### Standardized Distribution Visualization

The following figure compares the standardized sample means with the theoretical standard normal density curve.

The blue histograms represent standardized sample means, the dashed red lines indicate zero, and the purple curves represent the standard normal density.

![CLT Standardized Sampling Distributions](figures/central_limit_theorem_simulation_standardized_results.png)

All four histograms use the same x-axis range of −4 to 4, allowing their shapes to be compared directly.

For small sample sizes, the standardized distributions differ noticeably from the standard normal curve.

For larger sample sizes, the simulated distributions more closely resemble the theoretical normal distribution.

This visually demonstrates the Central Limit Theorem.

## What I Learned

This simulation demonstrates the Central Limit Theorem.

Even when the original population is not normally distributed, the sampling distribution of the sample mean approaches a normal distribution as sample size increases, provided the population satisfies the theorem's conditions.

Importantly, the Central Limit Theorem does not say that the original observations become normally distributed. Instead, it describes the behavior of sample means calculated from repeated independent samples.

The simulation also showed that increasing sample size reduces the variability of the sample mean. The theoretical standard error decreases proportionally to the inverse square root of sample size, and the simulated standard deviations closely matched this prediction.

Another important distinction is that standardization does not automatically create a normal distribution. Standardized sample means can still be strongly skewed for small sample sizes.

The normal approximation improves as sample size increases, as demonstrated by both the histograms and the proportions falling within standard normal intervals.

Together, these results illustrate why the Central Limit Theorem is fundamental to statistical inference.

## Files

- `central_limit_theorem_simulation.py`
- `figures/central_limit_theorem_simulation_results.png`
- `figures/central_limit_theorem_simulation_standardized_results.png`

## Possible Future Extension

A future version of this module could compare different population distributions, such as uniform, binomial, and normal distributions, to investigate how population shape affects the convergence of standardized sample means toward the normal distribution.