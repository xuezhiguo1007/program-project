from prefect import flow, task
from datetime import datetime


@task
def run_job():
    print(f"[Project A] Run at {datetime.now()}")


@flow(name="project-a-flow")
def project_a_flow():
    run_job()
