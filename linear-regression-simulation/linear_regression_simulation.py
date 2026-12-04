import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress
from pathlib import Path

figures_dir = Path(__file__).resolve().parent / "figures"
figures_dir.mkdir(exist_ok=True)

def run_noise_experiment(rng, true_intercept, true_slope):
    n_noise = 100
    noise_levels = [2, 4, 8, 12, 20, 40, 80, 160]

    study_hours = rng.uniform(low=0.0, high=10.0, size=n_noise)
    base_noise = rng.normal(loc=0.0, scale=1.0, size=n_noise)

    rmse_values = []
    r_squared_values = []

    for level in noise_levels:
        noise = base_noise * level
        scores = true_intercept + true_slope * study_hours + noise

        result = linregress(study_hours, scores)
        slope = result.slope
        intercept = result.intercept

        predicted_scores = intercept + slope * study_hours
        residuals = scores - predicted_scores

        sse = np.sum(residuals ** 2)
        mse = sse / n_noise
        rmse = np.sqrt(mse)

        sst = np.sum((scores - np.mean(scores)) ** 2)
        r_squared = 1 - (sse / sst)

        rmse_values.append(rmse)
        r_squared_values.append(r_squared)

        if level == 8:
            example_study_hours = study_hours.copy()
            example_scores = scores.copy()
            example_slope = slope
            example_intercept = intercept

        print(f"\nNoise Standard Deviation: {level}")
        print(f"Estimated Slope: {slope:.4f}")
        print(f"Intercept: {intercept:.4f}")
        print(f"RMSE: {rmse:.4f}")
        print(f"R-squared: {r_squared:.4f}")

    return (
        noise_levels,
        rmse_values,
        r_squared_values,
        example_study_hours,
        example_scores,
        example_slope,
        example_intercept
    )


def run_sample_size_experiment(rng, true_intercept, true_slope):
    num_simulations = 1000
    sample_sizes = [30, 100, 300, 1000]
    noise_std = 20.0

    mean_slope_values = []
    std_slope_values = []

    for sample_size in sample_sizes:
        slope_estimates = []

        for i in range(num_simulations):
            study_hours = rng.uniform(
                low=0.0,
                high=10.0,
                size=sample_size
            )

            noise_values = rng.normal(
                loc=0.0,
                scale=noise_std,
                size=sample_size
            )

            scores = true_intercept + true_slope * study_hours + noise_values

            result = linregress(study_hours, scores)

            slope_estimates.append(result.slope)

        slope_estimates_mean = np.mean(slope_estimates)
        slope_estimates_std = np.std(slope_estimates, ddof=1)

        mean_slope_values.append(slope_estimates_mean)
        std_slope_values.append(slope_estimates_std)

        print(f"\nSample size: {sample_size}")
        print(f"Mean Estimated Slope: {slope_estimates_mean:.4f}")
        print(f"Standard Deviation of Estimated Slopes: {slope_estimates_std:.4f}")

    return (
        sample_sizes,
        mean_slope_values,
        std_slope_values,
        slope_estimates,
        sample_size
    )


def plot_noise_vs_rmse(noise_levels, rmse_values):
    fig, ax = plt.subplots()

    ax.plot(noise_levels, rmse_values, marker="o")
    ax.set_xlabel("Noise Standard Deviation")
    ax.set_ylabel("RMSE (Exam Score Points)")
    ax.set_title("Effect of Noise on Regression RMSE")

    fig.savefig(
        figures_dir / "noise_vs_rmse.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def plot_noise_vs_r_squared(noise_levels, r_squared_values):
    fig, ax = plt.subplots()

    ax.plot(noise_levels, r_squared_values, marker="o")
    ax.set_xlabel("Noise Standard Deviation")
    ax.set_ylabel("R-Squared")
    ax.set_title("Effect of Noise on R-Squared")

    fig.savefig(
        figures_dir / "noise_vs_r_squared.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def plot_sample_size_vs_slope_std(sample_sizes, std_slope_values):
    fig, ax = plt.subplots()

    ax.plot(sample_sizes, std_slope_values, marker="o")
    ax.set_xlabel("Sample Size")
    ax.set_ylabel("Standard Deviation of Estimated Slope Values")
    ax.set_title("Effect of Sample Size on Slope Estimation Precision")

    fig.savefig(
        figures_dir / "sample_size_vs_slope_std.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def plot_slope_sampling_distribution(slope_estimates, true_slope, sample_size):
    fig, ax = plt.subplots()

    ax.hist(
        slope_estimates,
        bins=30,
        color="skyblue",
        edgecolor="black"
    )

    ax.axvline(
        x=true_slope,
        color="red",
        linestyle="--",
        label="True Slope"
    )

    ax.set_xlabel("Estimated Slope")
    ax.set_ylabel("Frequency")
    ax.set_title(
        f"Sampling Distribution of the Estimated Regression Slope (n = {sample_size})"
    )
    ax.legend()

    fig.savefig(
        figures_dir / "slope_sampling_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def plot_regression_scatterplot(
    example_study_hours,
    example_scores,
    example_slope,
    example_intercept,
    true_slope,
    true_intercept
):
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.scatter(
        example_study_hours,
        example_scores,
        color="skyblue",
        edgecolor="black",
        alpha=0.7,
        label="Simulated Observations"
    )

    x_line = np.linspace(0, 10, 100)

    true_line = true_intercept + true_slope * x_line
    fitted_line = example_intercept + example_slope * x_line

    ax.plot(
        x_line,
        fitted_line,
        color="black",
        linewidth=2,
        label="Fitted Regression Line"
    )

    ax.plot(
        x_line,
        true_line,
        color="red",
        linestyle="--",
        linewidth=2,
        label="True Regression Line"
    )

    ax.set_title("Linear Regression: Study Hours vs. Exam Scores")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Exam Score")
    ax.set_xlim(0, 10)

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.18),
        ncol=2
    )

    fig.subplots_adjust(bottom=0.32)

    fig.savefig(
        figures_dir / "regression_scatterplot.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)


def main():
    rng = np.random.default_rng(42)

    true_intercept = 50.0
    true_slope = 4.0

    (
        noise_levels,
        rmse_values,
        r_squared_values,
        example_study_hours,
        example_scores,
        example_slope,
        example_intercept
    ) = run_noise_experiment(rng, true_intercept, true_slope)

    (
        sample_sizes,
        mean_slope_values,
        std_slope_values,
        slope_estimates,
        sample_size
    ) = run_sample_size_experiment(rng, true_intercept, true_slope)

    plot_noise_vs_rmse(noise_levels, rmse_values)

    plot_noise_vs_r_squared(noise_levels, r_squared_values)

    plot_sample_size_vs_slope_std(sample_sizes, std_slope_values)

    plot_slope_sampling_distribution(
        slope_estimates,
        true_slope,
        sample_size
    )

    plot_regression_scatterplot(
        example_study_hours,
        example_scores,
        example_slope,
        example_intercept,
        true_slope,
        true_intercept
    )


if __name__ == "__main__":
    main()