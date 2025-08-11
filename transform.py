import polars as pl
import os
import glob

BASE_PATH = "data/"


def flatten_df(df: pl.DataFrame) -> pl.DataFrame:
    while True:
        nested_cols = [
            (col, dtype)
            for col, dtype in df.schema.items()
            if dtype == pl.Struct or dtype == pl.List
        ]
        if not nested_cols:
            break

        for col, dtype in nested_cols:
            if dtype == pl.Struct:
                struct_cols = [
                    f"{col}_{field}" for field in df.select(col).unnest(col).columns
                ]
                df = df.with_columns(
                    df.select(col)
                    .unnest(col)
                    .rename(
                        {
                            old: new
                            for old, new in zip(
                                df.select(col).unnest(col).columns, struct_cols
                            )
                        }
                    )
                )
                df = df.drop(col)

            elif dtype == pl.List:
                df = df.explode(col)

    return df


def json_to_csv():
    for file in glob.glob(os.path.join(BASE_PATH, "*.json")):
        print(f"Processing => {file}")
        file_name = os.path.basename(file).split(".")[0]
        df = pl.read_json(file)

        df_flat = flatten_df(df)
        output_file = os.path.join(BASE_PATH, f"{file_name}.csv")
        if os.path.exists(output_file):
            print("Alread exists. Skipping...")
            continue
        df_flat.write_csv(output_file)
        print(f"Saved => {output_file}")


if __name__ == "__main__":
    json_to_csv()
