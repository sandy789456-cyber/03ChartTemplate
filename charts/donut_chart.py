import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    fig, ax = plt.subplots()

    colors = COLORS["categorical"][:len(df)]

    wedges, texts, autotexts = ax.pie(
        df["Revenue"],
        labels=df["Segment"],
        autopct="%1.1f%%",
        startangle=90,
        colors=colors
    )

    # 中間挖空
    centre_circle = plt.Circle(
        (0, 0),
        0.65,
        fc="white"
    )

    ax.add_artist(
        centre_circle
    )

    ax.set_title(
        "Revenue Mix"
    )

    plt.tight_layout()

    return fig, ax

