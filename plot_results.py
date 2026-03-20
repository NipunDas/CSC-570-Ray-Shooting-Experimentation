"""Disclaimer: Visualization code is LLM-generated"""
import matplotlib.pyplot as plt

def plot_runtime_comparison(
    ns: list[float],
    runtimes: dict[str, list[float]],
) -> None:
    """
    Plot all algorithms on the same figure.

    ns: input sizes
    runtimes: mapping from algorithm name -> list of runtimes
    """
    plt.figure(figsize=(8, 5))

    for algorithm_name, ys in runtimes.items():
        plt.plot(ns, ys, marker='o', label=algorithm_name)

    plt.xlabel('Input size n (total vertex count across polygons)')
    plt.ylabel('Runtime (seconds)')
    plt.title('Algorithm Runtime Comparison')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plot_preprocess_comparison(
    ns: list[float],
    runtimes: dict[str, list[float]],
) -> None:
    """
    Plot all algorithms on the same figure.

    ns: input sizes
    runtimes: mapping from algorithm name -> list of preprocessing times
    """
    plt.figure(figsize=(8, 5))

    for algorithm_name, ys in runtimes.items():
        plt.plot(ns, ys, marker='o', label=algorithm_name)

    plt.xlabel('Input size n (total vertex count across polygons)')
    plt.ylabel('Pre-processing time (seconds)')
    plt.title('Algorithm Pre-processing Time Comparison')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def scaled_baseline(
    ns: list[float],
    reference_ys: list[float],
    growth_fn,
) -> list[float]:
    """
    Create a baseline curve like O(n) or O(sqrt(n)), scaled so it
    roughly matches the reference data.

    We scale the baseline so that its last point matches the last
    runtime in reference_ys.
    """
    baseline = [growth_fn(n) for n in ns]

    if baseline[-1] == 0:
        return baseline

    scale = reference_ys[-1] / baseline[-1]
    return [scale * x for x in baseline]


def plot_algorithm_with_baseline(
    ns: list[float],
    ys: list[float],
    algorithm_name: str,
    baseline_name: str,
    growth_fn,
) -> None:
    """
    Plot one algorithm against a scaled asymptotic baseline.
    """
    baseline_ys = scaled_baseline(ns, ys, growth_fn)

    plt.figure(figsize=(8, 5))
    plt.plot(ns, ys, marker='o', label=algorithm_name)
    plt.plot(ns, baseline_ys, linestyle='--', label=baseline_name)

    plt.xlabel('Input size n')
    plt.ylabel('Runtime (seconds)')
    plt.title(f'{algorithm_name} vs {baseline_name}')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

ns = [6006, 59565, 596745, 1192307]
naive = [0.0030778250, 0.0292517334, 0.3075225667, 0.6155774334]
naive_preprocess = [0, 0, 0, 0]
uniform = [0.0000561586, 0.0000734750, 0.0000546760, 0.0000550000]
uniform_preprocess = [0.0006298750, 0.0066048750, 0.0729677080, 0.1588358330]

if __name__ == '__main__':
    plot_algorithm_with_baseline(ns, uniform, 'Uniform Grid Algorithm', 'Constant (O(1))', lambda _: sum(uniform) / len(uniform))
