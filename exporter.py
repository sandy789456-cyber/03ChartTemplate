from pathlib import Path


def save_chart(
    fig,
    filename,
    folder="output",
    dpi=300
):
    Path(folder).mkdir(
        parents=True,
        exist_ok=True
    )

    filepath = Path(folder) / filename

    fig.savefig(
        filepath,
        dpi=dpi,
        bbox_inches="tight"
    )

    print(f"Saved: {filepath}")