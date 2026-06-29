import matplotlib.pyplot as plt
import numpy as np

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    values = df["Value"].values
    categories = df["Category"].values

    cumulative = np.cumsum(values)

    starts = np.insert(
        cumulative[:-1],
        0,
        0
    )

    colors = [

        COLORS["positive"]
        if v > 0
        else COLORS["negative"]

        for v in values
    ]

    ax.bar(
        categories,
        values,
        bottom=starts,
        color=colors
    )

    # Connector line
    for i in range(len(values)-1):

        ax.plot(
            [i, i+1],
            [cumulative[i], cumulative[i]],
            color="gray",
            linestyle="--",
            linewidth=1
        )

    ax.set_title(
        "Profit Bridge"
    )

    ax.set_ylabel(
        "Amount"
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax