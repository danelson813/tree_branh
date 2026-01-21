# helpers/utils.py

import pandas as pd
import duckdb


def create_df(list_):
    df = pd.DataFrame(list_)
    return df


def send_2db(df_: pd.DataFrame) -> None:
    conn = duckdb.connect("src/data/results.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS data AS SELECT * FROM df_;
    """)
    conn.commit()
    conn.close()

    return None


def create_csv(df_: pd.DataFrame) -> None:
    df_.to_csv("src/data/results.csv", index=False)
    return None


def check_db():
    conn = duckdb.connect("src/data/results.db")
    cursor = conn.cursor()
    df2 = cursor.execute("""SELECT * FROM data ;""").df()
    print(df2.head())
    conn.close()
    return None
