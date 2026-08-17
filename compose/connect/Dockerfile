FROM apache/spark:3.5.0

# include necessary jars for connect and s3 storage
USER root
RUN apt-get update && apt-get install -y docker.io
RUN usermod -aG docker spark
USER spark
COPY ./jars/ /opt/spark/jars
COPY start-connect-server-custom.sh /opt/spark/sbin/
