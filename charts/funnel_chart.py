import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    values = df["Count"]
    stages = df["Stage"]

    max_value = values.max()

    colors = COLORS["sequential"][:len(df)]

    ax.barh(
        stages,
        values,
        color=colors
    )

    ax.invert_yaxis()

    ax.set_xlim(
        0,
        max_value * 1.1
    )

    ax.set_title(
        "Sales Funnel"
    )

    ax.set_xlabel(
        "Count"
    )

    for i, value in enumerate(values):

        ax.text(
            value + 10,
            i,
            f"{value:,}",
            va="center"
        )

    plt.tight_layout()

    return fig, ax

