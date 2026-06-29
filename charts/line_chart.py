import matplotlib.pyplot as plt

from style import apply_style
from theme import COLORS


def plot(df):

    apply_style()

    df = df.copy()

    # # 3個月移動平均
    # df["MA3"] = (
    #     df["Sales"]
    #     .rolling(3)
    #     .mean()
    # )

    fig, ax = plt.subplots()

    # 原始資料
    ax.plot(
        df["Month"],
        df["Sales"],
        label="Sales",
        linewidth=2.5,
        marker="o",
        color=COLORS["primary"]
    )

    # # Moving Average
    # ax.plot(
    #     df["Month"],
    #     df["MA3"],
    #     label="MA(3)",
    #     linewidth=2,
    #     linestyle="--"
    # )

    ax.set_title(
        "Monthly Sales Trend"
    )

    ax.set_ylabel(
        "Sales"
    )

    ax.legend()

    ax.grid(
        linestyle="--",
        alpha=0.5
    )

    plt.tight_layout()

    return fig, ax

