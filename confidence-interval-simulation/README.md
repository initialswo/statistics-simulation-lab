# Confidence Interval Simulation

## Question

How often does a 95% confidence interval contain the true population mean?

This simulation explores the meaning of confidence intervals through repeated sampling and examines how often the intervals capture the true population mean.

## Method

The simulation creates a population of 10,000 random integer values between 1 and 100. The program calculates the true mean of this population, then repeatedly takes random samples of size 30 without replacement.

For each sample, the program:

1. Calculates the sample mean.
2. Calculates the sample standard deviation.
3. Calculates the standard error.
4. Constructs a 95% confidence interval using the Student's t-distribution.
5. Checks whether the interval contains the true population mean.

The confidence interval is calculated using:

**Sample mean ± t-critical value × standard error**

Where:

**Standard error = sample standard deviation / √(sample size)**

Because the population standard deviation is estimated using the sample standard deviation, the program uses a t-critical value with n − 1 degrees of freedom.

For a sample size of 30 and a 95% confidence level, the t-critical value is approximately 2.045.

The confidence level is configurable, allowing the program to construct intervals at different confidence levels.

The simulation generates 5,000 confidence intervals and calculates the percentage that contain the true population mean.

To keep the visualization readable, only the first 100 intervals are plotted.

A fixed random seed of 42 makes the results reproducible.

## Result

The simulation produced the following results:

| Statistic | Result |
|---|---:|
| Population size | 10,000 |
| Population mean | 51.27 |
| Sample size | 30 |
| Confidence level | 95% |
| Simulated intervals | 5,000 |
| Intervals containing the population mean | 4,745 |
| Intervals missing the population mean | 255 |
| Observed capture rate | 94.90% |

The observed capture rate of 94.90% was very close to the intended confidence level of 95%.

The intervals do not all contain the population mean. Even when the confidence interval procedure is working correctly, some intervals will miss the true value because of sampling variability.

Using 5,000 intervals instead of 100 provides a more stable estimate of the procedure's actual coverage probability.

The t-based interval is an approximate 95% confidence procedure in this simulation because the population is discrete rather than normally distributed. The relatively small sampling fraction also makes the finite-population correction negligible.

### Visualization

The program creates a plot displaying the first 100 simulated confidence intervals.

In the plot:

- **Green intervals:** Intervals that captured the true population mean.
- **Red intervals:** Intervals that missed the true population mean.
- **Black dashed vertical line:** The true population mean.

![Confidence Interval Simulation Results](figures/confidence_interval_simulation_results.png)

The visualization demonstrates that most intervals contain the true population mean, while a smaller proportion miss it.

Each interval represents a different random sample from the same population.

## What I Learned

This simulation demonstrates the meaning of a confidence interval through repeated sampling.

A 95% confidence interval does not mean that one specific interval has a 95% probability of containing the true population mean after the interval is constructed.

Instead, a 95% confidence procedure is designed so that approximately 95% of the intervals constructed through repeated sampling contain the true population mean, under the appropriate assumptions.

The simulation also demonstrates why the t-distribution is commonly used when the population standard deviation is unknown and must be estimated from the sample.

Finally, increasing the number of simulated intervals showed how Monte Carlo estimates become more stable with additional repetitions. The observed capture rate moved from 92% with 100 intervals to 94.90% with 5,000 intervals.

This helped me understand confidence intervals as a long-run repeated-sampling concept, rather than just a formula.

## Files

- `confidence_interval_simulation.py`
- `README.md`
- `figures/confidence_interval_simulation_results.png`

## Possible Future Extension

A future version of this module could compare different sample sizes to investigate how larger samples affect confidence interval width and coverage.

Another extension could compare different confidence levels, such as 90%, 95%, and 99%, to demonstrate the relationship between confidence level, interval width, and coverage probability.