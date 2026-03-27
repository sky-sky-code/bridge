from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

default_args = {
    'owner': 'data_team',
    'depends_on_past': False,
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2024, 1, 1),
}

with DAG(
    'meltano_etl_pipeline',
    default_args=default_args,
    description='Запуск Meltano ETL пайплайна в Docker контейнере',
    schedule_interval="* * * * *",  # Каждый день в 02:00 (в ночное время)
    catchup=False,
    max_active_runs=1,
    tags=['meltano', 'etl', 'docker'],
) as dag:

    run_meltano = DockerOperator(
        task_id='run_meltano_elt',
        image='mymeltano',
        api_version='auto',
        auto_remove='never',
        container_name='meltano_{{ task_instance.task_id }}_{{ ts_nodash }}',
        command=["sh", "-c", "cp /tmp/meltano.yml /meltano/meltano.yml && meltano run tap-lk2-customer_customer target_lk2"],
        docker_url='unix://var/run/docker.sock',
        mounts=[
            Mount(
                source='bridge_meltano_project',
                target='/tmp',
                type='volume'
            ),
        ],
        working_dir='/meltano',
        tty=True,
        user='root',
    )

    run_meltano