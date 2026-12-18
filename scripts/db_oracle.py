import os
import oracledb
import pandas as pd
import numpy as np


def _to_oracle_val(val):
    if val is None or pd.isna(val):
        return None
    if isinstance(val, (np.integer,)):
        return int(val)
    if isinstance(val, (np.floating,)):
        return float(val)
    if isinstance(val, (np.bool_,)):
        return bool(val)
    return val
#ket noi database
def get_connection():
    user = os.getenv("ORACLE_USER","BAI_TEST")
    password = os.getenv("ORACLE_PASSWORD","")
    dsn = os.getenv("ORACLE_DSN","")
    if not all([user,password,dsn]):
        raise ValueError("Thieu user/password/dsn")
    return oracledb.connect(user=user,password=password,dsn =dsn)

# truncate tables
def truncate_tables(conn,tables:list[str]):
    with conn.cursor() as cur:
        for table in tables:
            cur.execute(f"TRUNCATE TABLE {table}")
    conn.commit()
    print(f"Truncate: {','.join(tables)}")

#insert du lieu
def insert_df(conn, df: pd.DataFrame,table:str):
    if df.empty:
        print(f"{table} khong co du lieu")
        return
    clean_df = df.where(pd.notnull(df), None)
    cols = list(clean_df.columns)
    col_sql = ",".join(cols) # lay danh sach cot trong bang
    bind_sql = ",".join([f":{i + 1}" for i in range(len(cols))]) #du lieu chen vao
    sql = f"INSERT INTO {table} ({col_sql}) VALUES ({bind_sql})" #cau lenh sql de chen du lieu
    rows = [
        tuple(_to_oracle_val(v) for v in r)
        for r in clean_df.itertuples(index=False, name=None)
    ]

    with conn.cursor() as cur:
        cur.executemany(sql, rows)
    conn.commit()
    print(f"da them {len(rows)} rows into {table}")
