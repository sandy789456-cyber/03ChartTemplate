import matplotlib.pyplot as plt

from theme import COLORS
from style import apply_style

def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    bars = ax.bar(
        df["category"],
        df["sales"],
        color=COLORS["primary"]
    )

    ax.set_title("Sales by Category")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    for bar in bars:

        h = bar.get_height()

        ax.text(
            bar.get_x() + bar.get_width()/2,
            h,
            f"{h:,}",
            ha="center"
        )

    plt.tight_layout()

    return fig, ax

