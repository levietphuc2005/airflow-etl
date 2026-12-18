import os
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
if str(CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(CURRENT_DIR))

from db_oracle import get_connection, insert_df, truncate_tables
from transform_excel import prepare_data


def run_etl():
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))
    data_map = prepare_data(data_dir)
    conn = get_connection()
    try:
        truncate_tables(
            conn,
            [
                "FACT_BAN_HANG",
                "DIM_KHACH_HANG",
                "DIM_SAN_PHAM",
                "DIM_NHAN_VIEN",
                "DIM_CHI_NHANH",
                "KPI_TEMPLATE",
            ],
        )
        insert_df(conn, data_map["DIM_KHACH_HANG"], "DIM_KHACH_HANG")
        insert_df(conn, data_map["DIM_SAN_PHAM"], "DIM_SAN_PHAM")
        insert_df(conn, data_map["DIM_NHAN_VIEN"], "DIM_NHAN_VIEN")
        insert_df(conn, data_map["DIM_CHI_NHANH"], "DIM_CHI_NHANH")
        insert_df(conn, data_map["KPI_TEMPLATE"], "KPI_TEMPLATE")
        insert_df(conn, data_map["FACT_BAN_HANG"], "FACT_BAN_HANG")
    finally:
        conn.close()


if __name__ == "__main__":
    run_etl()