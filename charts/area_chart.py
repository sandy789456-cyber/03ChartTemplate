import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    ax.plot(
        df["Month"],
        df["Sales"],
        linewidth=2.5,
        color=COLORS["primary"]
    )

    ax.fill_between(
        df["Month"],
        df["Sales"],
        alpha=0.25,
        color=COLORS["primary"]
    )

    ax.set_title("Monthly Sales Area Trend")
    ax.set_ylabel("Sales")

    ax.grid(
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

