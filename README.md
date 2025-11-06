# Airflow DAGs

## Description
This repository contains necessary DAGs that runs locally via Docker Container. 
DAGs will pull image from gitlab registry.

## 1. Setup
- Create dockerfile in designated ETL repository (in this case Flight ETL)
- Setup gitlab registry
- Setup deploy token in gitlab
- Create DAGs script
- Setup connection on Airflow UI, so Airflow can pull image from gitlab registry

## 2. DAGs
- This flight_dags.py will run every 10 minutes
- There are 2 jobs/tasks (Flight-Activity and Flight-Schedule)
- Operator : DockerOperator with LocalExecutor

## 3. Result
- Success Task
![Jeffa Triana Putra](Flight-Activity-success-task.jpg)

![Jeffa Triana Putra](Flight-Schedule-success-task.jpg)

- Failed Task (Localhost access problem)
![Jeffa Triana Putra](Flight-Activity-failed-task.jpg)