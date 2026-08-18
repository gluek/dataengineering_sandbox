# Data Engineering Sandbox
This is a simple data engineering sandbox to experiment with different popular data engineering frameworks.
It is deployed with docker compose and currently includes:

- Garage S3 storage
- Spark Cluster with Master and two Workers
- Jupyter Lab Server (important to run the python files from within the compose network)
- Preinstalled packages for Apache Beam (DirectRunner) and S3 Storage on Jupyter


## Install

### Docker Compose

- Have Docker and Docker Compose installed
- Get the required jars by executing `./compose/connect/get_jars.sh`
- Run `docker compose up` from within the compose directory
- Docker pulls and builds the required containers and starts the stack

### S3 CLI

- Install Rclone for your system
- Verify Rclone can connect to your local bucket and copy the test data to the bucket

```bash
rclone --config ./test_data/rclone.conf lsd garage-s3:
# Should return bucket1 
# Copy test data
rclone --config ./test_data/rclone.conf copy ./test_data/weather.csv garage-s3:bucket1
# Verify test data is in bucket
rclone --config ./test_data/rclone.conf ls garage-s3:bucket1
```

## Connect to Jupyter

- Connect to URL: [JupyterLab](http://localhost:8071/lab)
- Password is set to "sandbox"

## Connect to Apache Airflow

- Get generated admin password with `docker compose logs airflow | grep Password`
- Connect to URL [Airflow](http://localhost:8072/)
- Enter credentials `admin` and password above
