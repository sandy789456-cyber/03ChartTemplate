import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    ax.scatter(
        df["AdSpend"],
        df["Sales"],
        s=80,
        color=COLORS["primary"],
        alpha=0.8
    )

    ax.set_title("Ad Spend vs Sales")
    ax.set_xlabel("Ad Spend")
    ax.set_ylabel("Sales")

    ax.grid(
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax