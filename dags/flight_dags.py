from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount
import datetime

with DAG(
    "FlightETL",
    start_date=datetime.datetime(2025, 11, 6),
    schedule='*/10 * * * *', #Every 10 minutes
    catchup=False,
    # tags=["FlightETL", "docker", "daily", "flight", "activity", "schedule"]
) as dag:

    flight_activity = DockerOperator(
        task_id="flight_activity",
        image="registry.gitlab.com/jeffatriana/flight-etl:latest",
        docker_conn_id="gitlab_registry_flight_etl",
        command="--job_id=Flight-Activity.csv",
        docker_url="unix://var/run/docker.sock",
        auto_remove="never",
    )

    flight_schedule = DockerOperator(
        task_id="flight_schedule",
        image="registry.gitlab.com/jeffatriana/flight-etl:latest",
        docker_conn_id="gitlab_registry_flight_etl",
        command="--job_id=Flight-Schedule.csv",
        docker_url="unix://var/run/docker.sock",
        auto_remove="never",
    )

# flight_activity >> flight_schedule