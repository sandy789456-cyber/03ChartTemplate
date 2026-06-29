import matplotlib.pyplot as plt

from theme import *


def apply_style():

    # Figure

    plt.rcParams["figure.figsize"] = FIGSIZE

    plt.rcParams["figure.facecolor"] = COLORS["background"]

    # Titles

    plt.rcParams["axes.titlesize"] = TITLE_SIZE

    plt.rcParams["axes.labelsize"] = LABEL_SIZE

    # Text

    plt.rcParams["text.color"] = COLORS["text"]

    plt.rcParams["axes.labelcolor"] = COLORS["text"]

    plt.rcParams["xtick.color"] = COLORS["text"]

    plt.rcParams["ytick.color"] = COLORS["text"]

    # Ticks

    plt.rcParams["xtick.labelsize"] = TICK_SIZE

    plt.rcParams["ytick.labelsize"] = TICK_SIZE

    # Axes

    plt.rcParams["axes.edgecolor"] = COLORS["grid"]

    plt.rcParams["axes.axisbelow"] = True

    # Grid

    plt.rcParams["grid.color"] = COLORS["grid"]

    plt.rcParams["grid.linestyle"] = "--"

    plt.rcParams["grid.alpha"] = 0.5