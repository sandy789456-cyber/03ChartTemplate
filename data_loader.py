from pathlib import Path
import pandas as pd


def load_data(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    if path.suffix == ".csv":
        return pd.read_csv(path)

    if path.suffix in [".xlsx", ".xls"]:
        return pd.read_excel(path)

    raise ValueError(
        "Only .csv and .xlsx files supported"
    )


