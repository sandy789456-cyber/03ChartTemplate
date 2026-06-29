import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    ax.hist(
        df["Age"],
        bins=15,
        color=COLORS["primary"],
        alpha=0.8,
        edgecolor="white"
    )

    ax.set_title(
        "Customer Age Distribution"
    )

    ax.set_xlabel(
        "Age"
    )

    ax.set_ylabel(
        "Frequency"
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

