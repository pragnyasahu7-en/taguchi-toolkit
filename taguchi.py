
This code calculates S/N ratios, finds the best level for each factor, and generates main_effects.png.

import math
import matplotlib.pyplot as plt


def calculate_sn(response, kind="smaller"):
    """Calculate the S/N ratio for one experiment."""

    if isinstance(response, (int, float)):
        response = [response]

    if not response or any(x <= 0 for x in response):
        raise ValueError("Responses must be positive numbers.")

    if kind == "smaller":
        value = sum(x ** 2 for x in response) / len(response)
        return -10 * math.log10(value)

    elif kind == "larger":
        value = sum(1 / (x ** 2) for x in response) / len(response)
        return -10 * math.log10(value)

    else:
        raise ValueError("kind must be 'smaller' or 'larger'.")


def analyse_L9(levels, responses, kind="smaller"):
    """
    Analyse a Taguchi L9 experiment.

    levels: 9 rows containing speed, feed and depth levels.
    responses: 9 measured responses (or lists of repeated measurements).
    kind: 'smaller' or 'larger'.
    """

    if len(levels) != len(responses):
        raise ValueError("Levels and responses must have equal lengths.")

    if not levels or any(len(row) != 3 for row in levels):
        raise ValueError("Each experiment must contain 3 factor levels.")

    sn_ratios = [
        calculate_sn(response, kind)
        for response in responses
    ]

    factors = ["Speed", "Feed", "Depth"]
    main_effects = {}

    for factor_index, factor in enumerate(factors):
        level_values = sorted({
            row[factor_index] for row in levels
        })

        main_effects[factor] = {}

        for level in level_values:
            values = [
                sn_ratios[i]
                for i in range(len(levels))
                if levels[i][factor_index] == level
            ]

            main_effects[factor][level] = sum(values) / len(values)

    # Higher S/N ratio is always better.
    best_levels = tuple(
        max(main_effects[factor],
            key=main_effects[factor].get)
        for factor in factors
    )

    # Draw main-effects plots.
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    for i, factor in enumerate(factors):
        x = list(main_effects[factor].keys())
        y = list(main_effects[factor].values())

        axes[i].plot(x, y, marker="o")
        axes[i].set_title(factor)
        axes[i].set_xlabel("Level")
        axes[i].set_ylabel("Mean S/N Ratio")
        axes[i].grid(True)

    plt.tight_layout()
    plt.savefig("main_effects.png", dpi=300)
    plt.close()

    print("S/N Ratios:", sn_ratios)
    print("Main Effects:", main_effects)
    print("Best Levels (Speed, Feed, Depth):", best_levels)
    print("Plot saved as main_effects.png")

    return {
        "sn_ratios": sn_ratios,
        "main_effects": main_effects,
        "best_levels": best_levels
    }


if __name__ == "__main__":

    # Taguchi L9 orthogonal array
    levels = [
        [1, 1, 1],
        [1, 2, 2],
        [1, 3, 3],
        [2, 1, 2],
        [2, 2, 3],
        [2, 3, 1],
        [3, 1, 3],
        [3, 2, 1],
        [3, 3, 2]
    ]

    # Demonstration data: smaller-the-better
    responses = [12, 14, 16, 12, 14, 13, 12, 11, 13]

    analyse_L9(levels, responses, kind="smaller")
