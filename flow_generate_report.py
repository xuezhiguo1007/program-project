from prefect import flow, task
from datetime import datetime


@task
def fetch_user_data():
    print("📥 获取用户数据...")


@task
def generate_report():
    print("📊 生成用户报表...")


@flow(name="user-report-flow")
def user_report_flow():
    fetch_user_data()
    generate_report()
    print(f"✅ 报表生成完成：{datetime.now()}")


if __name__ == "__main__":
    user_report_flow()
