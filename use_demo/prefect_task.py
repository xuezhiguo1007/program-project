from prefect import flow, task
from datetime import datetime


@task
def process_data(data: str):
    """纯业务逻辑，不包含任何调度配
    置"""
    print(f"Processing data: {data} at {datetime.now()}")
    return data.upper()


@flow(name="data_pipeline")
def data_pipeline(data: str = "default_data"):
    """主流程只关注业务执行"""
    result = process_data(data)
    print(f"Final result: {result} at {datetime.now()}")
    return result
