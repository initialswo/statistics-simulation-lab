# Linear Regression Simulation

## Questions

How does random noise affect the accuracy and goodness of fit of a linear regression model?

How does sample size affect the precision of estimated regression slopes?

This simulation explores the behavior of ordinary least squares (OLS) linear regression using synthetic data with a known underlying relationship.

The main goal is to demonstrate how random noise and sample size affect regression estimates, residual errors, and sampling variability.

---

## Statistical Model

The simulation generates exam scores based on hours studied using the model:

**Y = 50 + 4X + ε**

where:

- X is the number of hours studied.
- Y is the simulated exam score.
- 50 is the true intercept.
- 4 is the true slope.
- ε is normally distributed random noise with mean 0 and standard deviation σ.

Study hours are uniformly distributed between 0 and 10.

The true slope of 4 means that each additional hour studied corresponds to an increase of 4 points in the expected exam score.

Random noise introduces variation around this underlying relationship.

Because the true slope and intercept are known, we can compare estimated regression parameters with their actual values.

The exam scores are synthetic and are not restricted to the range of 0–100.

---

## Simulation Setup

The simulation uses two experiments.

### Experiment 1: Effect of Random Noise

- Sample size: 100
- Noise standard deviations: 2, 4, 8, 12, 20, 40, 80, 160
- True slope: 4
- True intercept: 50
- Random seed: 42

The same study-hour observations and underlying random noise values are used for every noise level. Only the magnitude of the noise changes.

For each noise level, the program:

1. Scales the random noise by the selected standard deviation.
2. Generates exam scores using the statistical model.
3. Fits an OLS regression line.
4. Calculates predicted scores and residuals.
5. Calculates RMSE and R².
6. Records the results for comparison.

The program also preserves the dataset and fitted regression coefficients for the noise standard deviation of 8. These are used to visualize the simulated observations, fitted regression line, and true underlying relationship.

### Experiment 2: Effect of Sample Size

- Sample sizes: 30, 100, 300, 1000
- Noise standard deviation: 20
- Number of simulations per sample size: 1,000
- True slope: 4
- True intercept: 50

For each sample size, the program:

1. Generates 1,000 independent datasets.
2. Generates new study hours and random noise for each dataset.
3. Calculates exam scores using the statistical model.
4. Fits an OLS regression line to each dataset.
5. Records each estimated slope.
6. Calculates the mean and standard deviation of the 1,000 estimated slopes.

---

## Ordinary Least Squares Regression

Ordinary least squares estimates a linear relationship of the form:

**Ŷ = b₀ + b₁X**

where:

- b₀ is the estimated intercept.
- b₁ is the estimated slope.
- Ŷ is the predicted response value.

OLS finds the slope and intercept that minimize the sum of squared residuals.

A residual is the difference between an observed value and its predicted value:

**Residual = Observed value − Predicted value**

The sum of squared errors is:

**SSE = Σ(Yᵢ − Ŷᵢ)²**

Squaring the residuals prevents positive and negative errors from canceling each other out and places greater weight on larger errors.

---

## Regression Evaluation Metrics

### Root Mean Squared Error (RMSE)

RMSE measures the magnitude of prediction errors in the original units of the response variable.

**RMSE = √(SSE / n)**

A smaller RMSE indicates that observed values tend to be closer to the fitted regression line.

In this simulation, RMSE is calculated using the same observations used to fit the regression model. Therefore, it measures in-sample residual error rather than predictive performance on unseen data.

### Coefficient of Determination (R²)

R² measures the proportion of observed variation in the response variable explained by the fitted regression model.

**R² = 1 − SSE / SST**

where:

**SST = Σ(Yᵢ − mean(Y))²**

SST measures the total variation in the observed scores around their sample mean.

For example, an R² value of 0.75 means that the regression model explains 75% of the observed variation in the response variable.

A high R² indicates a strong fit to the observed data, but it does not necessarily guarantee accurate predictions on new observations.

---

## Results

### Experiment 1: Effect of Random Noise

Using 100 simulated observations and a fixed random seed of 42:

| Noise Standard Deviation | Estimated Slope | RMSE | R² |
|---|---:|---:|---:|
| 2 | 4.0153 | 1.9584 | 0.9689 |
| 4 | 4.0307 | 3.9169 | 0.8870 |
| 8 | 4.0613 | 7.8337 | 0.6658 |
| 12 | 4.0920 | 11.7506 | 0.4734 |
| 20 | 4.1533 | 19.5843 | 0.2500 |
| 40 | 4.3065 | 39.1686 | 0.0822 |
| 80 | 4.6130 | 78.3373 | 0.0251 |
| 160 | 5.2261 | 156.6746 | 0.0082 |

As noise increases, RMSE increases and R² decreases substantially.

At a noise standard deviation of 2, approximately 96.89% of the observed variation in exam scores is explained by the regression model.

At a noise standard deviation of 160, only approximately 0.82% is explained.

The estimated slope also moves farther from the true slope of 4 in this particular experiment.

Because the experiment uses the same underlying random noise values at every level, the slope estimation error and RMSE increase proportionally with the noise standard deviation.

This illustrates how increasing noise makes the underlying relationship more difficult to recover precisely from a fixed dataset.

However, greater noise does not introduce systematic bias into the OLS slope estimator under the simulation assumptions. Instead, it increases the variability of estimated slopes across repeated datasets.

### Experiment 2: Effect of Sample Size

Using 1,000 simulated datasets for each sample size:

| Sample Size | Mean Estimated Slope | Standard Deviation |
|---|---:|---:|
| 30 | 3.9985 | 1.3160 |
| 100 | 3.9958 | 0.6986 |
| 300 | 3.9924 | 0.4128 |
| 1000 | 3.9949 | 0.2109 |

The mean estimated slope remains close to the true slope of 4 for all sample sizes.

However, the standard deviation of the estimated slopes decreases substantially as sample size increases.

For example:

- At n = 30, the standard deviation is approximately 1.3160.
- At n = 1000, the standard deviation is approximately 0.2109.

This demonstrates that larger samples generally produce more precise estimates of the regression slope.

---

## Validation

The simulation results can be compared with the theoretical properties of OLS regression under the assumptions of the model.

### Unbiasedness of the Slope Estimator

Under the simulation assumptions, the expected value of the estimated slope is equal to the true slope:

**E[estimated slope] = 4**

Across all four sample sizes, the simulated mean estimated slope is very close to 4.

These results are consistent with the theoretical unbiasedness of the OLS slope estimator.

### Standard Error and Sample Size

The standard error of the estimated slope decreases approximately in proportion to the inverse square root of sample size:

**SE(estimated slope) ∝ 1 / √n**

This relationship applies when the error variance and distribution of the predictor remain fixed.

For example, increasing sample size from 100 to 1000 should reduce the standard error by approximately a factor of √10, or 3.16.

The simulated standard deviation decreases from approximately 0.6986 to 0.2109, which closely follows this expectation.

### Effect of Noise on RMSE

When the noise standard deviation increases from 2 to 20, RMSE increases from approximately 1.9584 to 19.5843.

Both quantities increase by a factor of 10.

This exact proportional relationship occurs because the experiment scales the same underlying random noise values while keeping the study-hour observations constant.

### Recovery of the Underlying Regression Relationship

For the dataset with noise standard deviation 8, the fitted regression coefficients were:

- Estimated intercept: 49.5896
- Estimated slope: 4.0613

The fitted regression equation was:

**Ŷ = 49.5896 + 4.0613X**

The true relationship was:

**E[Y | X] = 50 + 4X**

The estimated coefficients are close to the true coefficients, even though individual observations vary around the fitted line.

This demonstrates that a regression model can recover the underlying relationship reasonably accurately without predicting every individual observation precisely.

---

## Figures

### Simulated Observations and Regression Lines

This scatterplot shows 100 simulated observations using a noise standard deviation of 8.

The blue points represent simulated study hours and exam scores.

The solid black line represents the fitted OLS regression model, while the dashed red line represents the true underlying relationship.

![Linear Regression Scatterplot](figures/regression_scatterplot.png)

The two regression lines nearly overlap because the estimated slope and intercept are close to their true values.

However, the individual observations show substantial variation around the lines because of random noise.

This illustrates the distinction between accurately estimating an underlying relationship and accurately predicting individual outcomes.

### Effect of Noise on Regression RMSE

This figure shows how RMSE changes as the noise standard deviation increases.

![Effect of Noise on Regression RMSE](figures/noise_vs_rmse.png)

RMSE increases linearly because the experiment uses the same underlying observations and scales the random noise.

### Effect of Noise on R-Squared

This figure shows how the proportion of explained variation changes as random noise increases.

![Effect of Noise on R-Squared](figures/noise_vs_r_squared.png)

R² decreases nonlinearly as noise becomes increasingly dominant relative to the underlying linear relationship.

### Effect of Sample Size on Slope Estimation Precision

This figure shows the relationship between sample size and the empirical standard error of the estimated regression slope.

![Effect of Sample Size on Slope Precision](figures/sample_size_vs_slope_std.png)

As sample size increases, the standard deviation of the estimated slopes decreases.

### Sampling Distribution of the Estimated Regression Slope

This histogram shows the distribution of 1,000 estimated regression slopes using samples of size 1000.

![Sampling Distribution of Estimated Slopes](figures/slope_sampling_distribution.png)

The distribution is approximately bell-shaped and centered around the true slope of 4.

The vertical reference line indicates the true slope.

This visualization illustrates how repeated samples produce different slope estimates even when the underlying relationship remains unchanged.

---

## Concepts Practiced

This module demonstrates:

- Simple linear regression
- Ordinary least squares
- Slope and intercept estimation
- Predicted values and residuals
- Sum of squared errors
- Mean squared error
- Root mean squared error
- Coefficient of determination (R²)
- Random noise and its effects on regression
- Sampling distributions
- Unbiased estimation
- Sampling variability
- Standard errors
- Effects of sample size on estimation precision
- Statistical validation using repeated simulation
- Comparison of fitted and true regression relationships

---

## What I Learned

This simulation helped demonstrate how random noise affects the ability of linear regression to estimate and explain an underlying relationship.

Even when the true relationship between two variables is known, the estimated slope and intercept may differ from their true values because of random variation in the observations.

The noise experiment showed that increasing random noise increases residual errors and generally reduces the proportion of variation explained by the regression model. It also demonstrated that accurately estimating a slope and accurately predicting individual observations are not necessarily the same thing.

The regression scatterplot reinforced this distinction. The fitted regression line closely approximated the true underlying relationship, even though individual observations showed substantial variation around it.

The repeated sampling experiment showed that estimated slopes vary from sample to sample, even when the underlying population relationship remains unchanged.

Across many simulations, the average estimated slope remained close to the true slope of 4, demonstrating behavior consistent with the unbiasedness of ordinary least squares.

Increasing sample size substantially reduced the standard deviation of the estimated slopes, showing why larger samples generally produce more precise estimates.

Overall, the experiments demonstrate the relationship between random noise, regression accuracy, goodness of fit, sampling variability, and estimation precision.