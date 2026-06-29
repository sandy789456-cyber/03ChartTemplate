import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    bubble_size = (
        df["Profit"] * 20
    )

    scatter = ax.scatter(

        df["AdSpend"],

        df["Sales"],

        s=bubble_size,

        color=COLORS["primary"],

        alpha=0.6
    )

    ax.set_title(
        "Ad Spend vs Sales vs Profit"
    )

    ax.set_xlabel(
        "Ad Spend"
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.grid(
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

