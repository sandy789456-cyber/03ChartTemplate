import matplotlib.pyplot as plt

from theme import COLORS
from style import apply_style


def draw_kpi_card(fig, x, y, title, value, subtitle):

    fig.text(
        x,
        y,
        title,
        fontsize=12,
        color=COLORS["text"],
        weight="bold"
    )

    fig.text(
        x,
        y - 0.045,
        value,
        fontsize=26,
        color=COLORS["primary"],
        weight="bold"
    )

    fig.text(
        x,
        y - 0.08,
        subtitle,
        fontsize=10,
        color=COLORS["text"]
    )


def plot_dashboard(df):

    apply_style()

    fig = plt.figure(
        figsize=(16, 9),
        facecolor=COLORS["background"]
    )

    fig.suptitle(
        "Executive Sales Dashboard",
        fontsize=24,
        weight="bold",
        color=COLORS["text"],
        y=0.96
    )

    fig.text(
        0.05,
        0.91,
        "V2 Alpha dashboard prototype built from one connected CSV dataset",
        fontsize=11,
        color=COLORS["text"]
    )

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_customers = df["Customers"].sum()

    last_month_sales = df.iloc[-1]["Sales"]
    first_month_sales = df.iloc[0]["Sales"]
    growth = (last_month_sales - first_month_sales) / first_month_sales

    draw_kpi_card(
        fig,
        0.06,
        0.82,
        "Total Sales",
        f"{total_sales:,}",
        f"Monthly growth: {growth:.1%}"
    )

    draw_kpi_card(
        fig,
        0.38,
        0.82,
        "Total Profit",
        f"{total_profit:,}",
        "Profit generated from all segments"
    )

    draw_kpi_card(
        fig,
        0.70,
        0.82,
        "Total Customers",
        f"{total_customers:,}",
        "Accumulated customer count"
    )

    ax_bar = fig.add_axes([0.06, 0.43, 0.40, 0.28])
    ax_donut = fig.add_axes([0.55, 0.43, 0.35, 0.28])
    ax_area = fig.add_axes([0.08, 0.08, 0.82, 0.25])

    product_sales = (
        df.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    ax_bar.bar(
        product_sales.index,
        product_sales.values,
        color=COLORS["primary"]
    )

    ax_bar.set_title("Sales by Product")
    ax_bar.set_ylabel("Sales")
    ax_bar.grid(axis="y", linestyle="--", alpha=0.4)

    segment_sales = (
        df.groupby("Segment")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    colors = COLORS["categorical"][:len(segment_sales)]

    wedges, texts, autotexts = ax_donut.pie(
        segment_sales.values,
        labels=segment_sales.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=colors
    )

    centre_circle = plt.Circle(
        (0, 0),
        0.65,
        fc=COLORS["background"]
    )

    ax_donut.add_artist(centre_circle)
    ax_donut.set_title("Sales Mix by Segment")

    monthly_sales = (
        df.groupby("Month", sort=False)["Sales"]
        .sum()
    )

    ax_area.plot(
        monthly_sales.index,
        monthly_sales.values,
        linewidth=2.5,
        color=COLORS["primary"]
    )

    ax_area.fill_between(
        monthly_sales.index,
        monthly_sales.values,
        alpha=0.25,
        color=COLORS["primary"]
    )

    ax_area.set_title("Monthly Sales Trend")
    ax_area.set_ylabel("Sales")
    ax_area.grid(axis="y", linestyle="--", alpha=0.4)

    return fig