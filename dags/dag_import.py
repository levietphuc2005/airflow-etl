from datetime import timedelta
from pathlib import Path
import sys
import pendulum
from airflow.decorators import dag, task # type: ignore

TZ_VN = pendulum.timezone("Asia/Ho_Chi_Minh")

default_args = {
    "owner": "data_engineer",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}


@dag(
    dag_id="oracle_bai_test_daily_10am",
    default_args=default_args,
    start_date=pendulum.datetime(2026, 12, 1, 10, 0, tz=TZ_VN),
    schedule="0 10 * * *",
    catchup=False,
    tags=["oracle", "bai_test", "10am"],
)
def oracle_bai_test_daily_10am():
    @task
    def check_files():
        data_dir = Path("/opt/airflow/data")
        required = ["KPI Template.xlsx", "Modeling and DAX.xlsx"]
        missing = [name for name in required if not (data_dir / name).exists()]
        if missing:
            raise FileNotFoundError(f"Thiếu file nguồn trong {data_dir}: {missing}")
        print("Đã kiểm tra đủ 2 file Excel.")

    @task
    def import_oracle_task():
        scripts_dir = "/opt/airflow/scripts"
        if scripts_dir not in sys.path:
            sys.path.append(scripts_dir)
        from run_etl import run_etl

        run_etl()

    check_files() >> import_oracle_task()


oracle_bai_test_daily_10am()