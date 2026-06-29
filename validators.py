def validate_columns(
    df,
    required_columns
):

    missing = [

        col

        for col in required_columns

        if col not in df.columns
    ]

    if missing:

        raise ValueError(

            f"""
Missing columns:

{missing}

Expected:

{required_columns}

Found:

{list(df.columns)}
"""
        )