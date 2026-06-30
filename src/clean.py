import polars as pl


def clean_iris(input_path):
    """Read iris CSV, normalize column names, add sepal_ratio, and drop nulls."""
    df = pl.read_csv(input_path)

    return (
        df
        .rename({c: c.lower().replace(".", "_") for c in df.columns})
        .with_columns(
            (pl.col("sepal_length") / pl.col("sepal_width")).alias("sepal_ratio")
        )
        .drop_nulls()
    )


