import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    ax.boxplot(
        df["Age"],

        patch_artist=True,

        boxprops=dict(
            facecolor=COLORS["primary"],
            alpha=0.5
        ),

        medianprops=dict(
            linewidth=2
        )
    )

    ax.set_title(
        "Customer Age Box Plot"
    )

    ax.set_ylabel(
        "Age"
    )

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

