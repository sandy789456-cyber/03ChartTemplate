import matplotlib.pyplot as plt
import squarify

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    labels = [

        f"{seg}\n{rev}"

        for seg, rev in zip(
            df["Segment"],
            df["Revenue"]
        )
    ]

    colors = COLORS["categorical"][
        :len(df)
    ]

    squarify.plot(

        sizes=df["Revenue"],

        label=labels,

        color=colors,

        alpha=0.85,

        ax=ax
    )

    ax.axis("off")

    ax.set_title(
        "Revenue Treemap"
    )

    plt.tight_layout()

    return fig, ax