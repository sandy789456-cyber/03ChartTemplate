import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    pivot_df = df.pivot(
        index="Year",
        columns="Region",
        values="Sales"
    )

    fig, ax = plt.subplots()

    pivot_df.plot(
        kind="bar",
        ax=ax,
        color=COLORS["categorical"][:3]
    )

    ax.set_title(
        "Regional Sales by Year"
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

