import os
from datetime import datetime, timedelta

from airflow.providers.amazon.aws.operators.s3 import S3ListOperator
from airflow.sdk import dag, task

os.environ["AWS_ACCESS_KEY_ID"] = "localgarageadmin"
os.environ["AWS_SECRET_ACCESS_KEY"] = "localgarageadmin"
os.environ["AWS_DEFAULT_REGION"] = "garage"
os.environ["AWS_ENDPOINT_URL"] = "http://garage:3900"

@dag(
    dag_id="s3_access_test",
    description="A simple access test to the Garage S3 storage",
    start_date=datetime(2021, 1, 1),
    tags=["example"],
)
def test_s3_access():
    @task()
    def print_objects(objects):
        print(objects)

    list_keys = S3ListOperator(
        task_id="list_keys",
        bucket="bucket1",
        aws_conn_id=None
    )

    print_objects(list_keys.output)

test_s3_access()
